import ast
import asyncio
import inspect
import math
import re
import time
import unittest
from pathlib import Path
from types import SimpleNamespace

BOT_PATH = Path(__file__).resolve().parents[1] / "bot.py"
TIMEOUT_CONSTS = frozenset({
    "REALTIME_DUB_PRIMARY_TIMEOUT_SECONDS",
    "REALTIME_DUB_SECONDARY_TIMEOUT_SECONDS",
    "REALTIME_DUB_GTTS_TIMEOUT_SECONDS",
})
BACKENDS = (
    ("shopaikey_minimax", "call_shopaikey_minimax_tts_bytes_with_speed"),
    ("key4u_minimax", "call_key4u_minimax_tts_bytes_with_speed"),
    ("direct_minimax", "call_direct_minimax_tts_bytes_with_speed"),
    ("edge_tts", "tts_edge_bytes"),
    ("gtts_fallback", "_google_translate_tts_fallback_bytes"),
)
EVENT_RE = re.compile(
    r"^realtime_tts_attempt backend=(?P<backend>[a-z0-9_]+) "
    r"outcome=(?P<outcome>pass|missing|failed|timeout|error|cancelled) "
    r"elapsed_ms=(?P<elapsed>\S+)$"
)


class MemoryLogger:
    def __init__(self, fail_info: bool = False):
        self.fail_info = fail_info
        self.info_calls = 0
        self.messages: list[str] = []

    def info(self, msg, *args, **kwargs):
        self.info_calls += 1
        if self.fail_info:
            raise RuntimeError("logger.info synthetic failure")
        rendered = msg % args if args else str(msg)
        self.messages.append(rendered)

    def warning(self, *args, **kwargs): return None
    error = debug = exception = warning


def _is_target_assign(node: ast.stmt) -> bool:
    if isinstance(node, ast.Assign):
        return any(isinstance(t, ast.Name) and t.id in TIMEOUT_CONSTS for t in node.targets)
    if isinstance(node, ast.AnnAssign):
        return isinstance(node.target, ast.Name) and node.target.id in TIMEOUT_CONSTS
    return False


def _load_target(logger: MemoryLogger, primitives: dict):
    lines = BOT_PATH.read_text(encoding="utf-8").splitlines(keepends=True)
    start = next(
        i for i, line in enumerate(lines)
        if line.startswith("async def realtime_dub_tts_bytes(")
    )
    constants = "".join(
        line for line in lines
        if any(line.startswith(name + " =") for name in TIMEOUT_CONSTS)
    )
    source = constants + "\n" + "".join(inspect.getblock(lines[start:]))
    tree = ast.parse(source, filename=str(BOT_PATH))
    selected = []
    for node in tree.body:
        if _is_target_assign(node):
            selected.append(node)
        elif isinstance(node, ast.AsyncFunctionDef) and node.name == "realtime_dub_tts_bytes":
            selected.append(node)
    mod = ast.fix_missing_locations(ast.Module(body=selected, type_ignores=[]))
    ns = {
        "asyncio": asyncio,
        "time": time,
        "logger": logger,
        "default_tts_voice_id": lambda gender="male", *a, **kw: f"synthetic-{gender}",
        **primitives,
    }
    exec(compile(mod, str(BOT_PATH), "exec"), ns)
    if "realtime_dub_tts_bytes" not in ns:
        raise AssertionError("realtime_dub_tts_bytes not found in bot.py")
    return ns["realtime_dub_tts_bytes"]


def _parse_attempt_events(messages: list[str]) -> list[tuple[str, str, float, str]]:
    events = []
    for raw in messages:
        if not raw.startswith("realtime_tts_attempt"):
            continue
        m = EVENT_RE.match(raw)
        if not m:
            raise AssertionError(f"Malformed attempt log: {raw!r}")
        elapsed = float(m.group("elapsed"))
        if not math.isfinite(elapsed) or elapsed < 0.0:
            raise AssertionError(f"Invalid elapsed_ms in log: {raw!r}")
        events.append((m.group("backend"), m.group("outcome"), elapsed, raw))
    return events


class RealtimeAttemptTraceTests(unittest.TestCase):
    def _build_primitives(self, handlers: dict):
        calls = []
        primitives = {}
        for label, fn_name in BACKENDS:
            async def _stub(*args, _label=label, _fn=handlers.get(label), **kwargs):
                calls.append((_label, args, kwargs))
                if _fn is None:
                    raise AssertionError(f"Unexpected call to {_label}")
                outcome = _fn(*args, **kwargs)
                if isinstance(outcome, BaseException):
                    raise outcome
                return outcome
            primitives[fn_name] = _stub
        return calls, primitives

    def _run(self, handlers: dict, *, fail_info: bool = False, **call_kwargs):
        logger = MemoryLogger(fail_info=fail_info)
        calls, primitives = self._build_primitives(handlers)
        fn = _load_target(logger, primitives)
        text = call_kwargs.pop("text", "hello world")
        result = asyncio.run(fn(text, **call_kwargs))
        return result, calls, logger, _parse_attempt_events(logger.messages)

    def test_01_first_success_logs_one_pass_and_skips_later(self):
        result, calls, _, events = self._run({
            "shopaikey_minimax": lambda *a, **kw: ("PASS", b"aud-1", "ok", 201),
        })
        self.assertEqual(result, ("PASS", b"aud-1", "shopaikey_minimax:ok", 201))
        self.assertEqual([c[0] for c in calls], ["shopaikey_minimax"])
        self.assertEqual([(b, o) for b, o, _, _ in events], [("shopaikey_minimax", "pass")])

    def test_02_missing_then_failed_then_success_order_preserved(self):
        result, calls, _, events = self._run({
            "shopaikey_minimax": lambda *a, **kw: ("MISSING", b"", "no_key", 0),
            "key4u_minimax": lambda *a, **kw: ("FAIL", b"", "bad_gw", 502),
            "direct_minimax": lambda *a, **kw: ("PASS", b"aud-3", "ok3", 202),
        })
        self.assertEqual(result, ("PASS", b"aud-3", "direct_minimax:ok3", 202))
        self.assertEqual([c[0] for c in calls], ["shopaikey_minimax", "key4u_minimax", "direct_minimax"])
        self.assertEqual([(b, o) for b, o, _, _ in events], [
            ("shopaikey_minimax", "missing"), ("key4u_minimax", "failed"), ("direct_minimax", "pass"),
        ])

    def test_03_timeout_then_exception_then_success_no_raw_exception(self):
        result, calls, _, events = self._run({
            "shopaikey_minimax": lambda *a, **kw: TimeoutError("raw-timeout-secret"),
            "key4u_minimax": lambda *a, **kw: RuntimeError("raw-error-secret"),
            "direct_minimax": lambda *a, **kw: ("PASS", b"aud-ok", "recovered", 200),
        })
        self.assertEqual(result, ("PASS", b"aud-ok", "direct_minimax:recovered", 200))
        self.assertEqual([c[0] for c in calls], ["shopaikey_minimax", "key4u_minimax", "direct_minimax"])
        self.assertEqual([(b, o) for b, o, _, _ in events], [
            ("shopaikey_minimax", "timeout"), ("key4u_minimax", "error"), ("direct_minimax", "pass"),
        ])
        for _, _, _, raw in events:
            self.assertNotIn("raw-timeout-secret", raw)
            self.assertNotIn("raw-error-secret", raw)

    def test_04_cancelled_propagates_with_single_log_and_no_fallback(self):
        logger = MemoryLogger()
        calls, primitives = self._build_primitives({
            "shopaikey_minimax": lambda *a, **kw: asyncio.CancelledError("cancel-marker"),
        })
        fn = _load_target(logger, primitives)
        with self.assertRaises(asyncio.CancelledError):
            asyncio.run(fn("hello"))
        self.assertEqual([c[0] for c in calls], ["shopaikey_minimax"])
        events = _parse_attempt_events(logger.messages)
        self.assertEqual([(b, o) for b, o, _, _ in events], [("shopaikey_minimax", "cancelled")])

    def test_05_logger_info_error_preserves_original_success_result(self):
        result, calls, logger, _ = self._run(
            {"shopaikey_minimax": lambda *a, **kw: ("PASS", b"aud-safe", "fine", 200)},
            fail_info=True,
        )
        self.assertEqual(result, ("PASS", b"aud-safe", "shopaikey_minimax:fine", 200))
        self.assertEqual([c[0] for c in calls], ["shopaikey_minimax"])
        self.assertGreaterEqual(logger.info_calls, 1)

    def test_06_secret_markers_excluded_from_events_and_failed_finite(self):
        markers = (
            "SYNTH_SECRET_TEXT_991", "SYNTH_VOICE_882", "SYNTH_VAULT_773",
            "SYNTH_RAW_DETAIL_664", "SYNTH_RAW_ERR_555", "SYNTH_OK_DETAIL_446",
        )
        _, _, _, events = self._run(
            {
                "shopaikey_minimax": lambda *a, **kw: ("FAIL", b"", "SYNTH_RAW_DETAIL_664", 500),
                "key4u_minimax": lambda *a, **kw: ValueError("SYNTH_RAW_ERR_555"),
                "direct_minimax": lambda *a, **kw: ("PASS", b"ok", "SYNTH_OK_DETAIL_446", 200),
            },
            text="SYNTH_SECRET_TEXT_991",
            voice_id="SYNTH_VOICE_882",
            voice_vault_id="SYNTH_VAULT_773",
        )
        self.assertEqual([(b, o) for b, o, _, _ in events], [
            ("shopaikey_minimax", "failed"), ("key4u_minimax", "error"), ("direct_minimax", "pass"),
        ])
        for _, _, _, raw in events:
            for marker in markers:
                self.assertNotIn(marker, raw)

    def test_07_custom_vault_first_three_fail_skips_edge_gtts_preserves_kwargs(self):
        result, calls, _, events = self._run(
            {
                "shopaikey_minimax": lambda *a, **kw: ("FAIL", b"", "e1", 503),
                "key4u_minimax": lambda *a, **kw: ("FAIL", b"", "e2", 503),
                "direct_minimax": lambda *a, **kw: ("FAIL", b"", "e3", 503),
            },
            voice_id="v-custom",
            gender="female",
            language_code="en",
            voice_vault_id="vault-123",
            speed=1.25,
        )
        self.assertEqual(result[0], "FAIL")
        self.assertEqual(result[1], b"")
        self.assertEqual(result[3], 0)
        self.assertEqual([c[0] for c in calls], ["shopaikey_minimax", "key4u_minimax", "direct_minimax"])
        self.assertEqual([(b, o) for b, o, _, _ in events], [
            ("shopaikey_minimax", "failed"), ("key4u_minimax", "failed"), ("direct_minimax", "failed"),
        ])
        for _, args, kwargs in calls:
            self.assertEqual(args, ("hello world",))
            self.assertEqual(kwargs["voice_id"], "v-custom")
            self.assertEqual(kwargs["voice_style"], "female")
            self.assertEqual(kwargs["voice_speed"], "1.25")
            self.assertEqual(kwargs["tts_language_boost"], "English")

    def test_08_empty_text_noop_without_calls_or_attempt_logs(self):
        result, calls, _, events = self._run({}, text="")
        self.assertEqual(result, ("PASS", b"", "empty_text", 0))
        self.assertEqual(calls, [])
        self.assertEqual(events, [])

    def test_09_failed_clock_preserves_result_without_invented_zero_timing(self):
        logger = MemoryLogger()
        _, primitives = self._build_primitives({
            "shopaikey_minimax": lambda *a, **kw: ("PASS", b"audio", "ok", 200),
        })
        fn = _load_target(logger, primitives)

        def unavailable_clock():
            raise RuntimeError("synthetic clock failure")

        fn.__globals__["time"] = SimpleNamespace(perf_counter=unavailable_clock)
        self.assertEqual(
            asyncio.run(fn("hello")),
            ("PASS", b"audio", "shopaikey_minimax:ok", 200),
        )
        self.assertEqual(logger.messages, [])


if __name__ == "__main__":
    unittest.main()
