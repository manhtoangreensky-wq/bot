import asyncio
from types import SimpleNamespace
import unittest

from test_p0_realtime_tts_attempt_trace import BACKENDS, MemoryLogger, _load_target

PASS_OUTCOME = ("PASS", b"audio", "ok", 200)
FAIL_OUTCOME = ("FAIL", b"", "synthetic-failure", 503)


class _DictSubclass(dict):
    pass


class RealtimeStartDeadlineTests(unittest.TestCase):
    def _build_harness(self, outcomes):
        logger = MemoryLogger()
        calls = []
        budgets = []
        primitives = {}
        for label, func_name in BACKENDS:
            async def _primitive(*args, _label=label, **kwargs):
                calls.append((_label, kwargs))
                outcome = outcomes.get(_label, FAIL_OUTCOME)
                if isinstance(outcome, BaseException):
                    raise outcome
                return outcome

            primitives[func_name] = _primitive
        target = _load_target(logger, primitives)
        return target, calls, budgets

    def _run_with_fake_wait_for(self, target, budgets, coro_factory):
        orig_asyncio = target.__globals__["asyncio"]

        async def _fake_wait_for(coro, timeout):
            budgets.append(timeout)
            return await coro

        target.__globals__["asyncio"] = SimpleNamespace(
            CancelledError=asyncio.CancelledError,
            TimeoutError=asyncio.TimeoutError,
            wait_for=_fake_wait_for,
        )

        async def _runner():
            try:
                return await coro_factory()
            finally:
                target.__globals__["asyncio"] = orig_asyncio

        return asyncio.run(_runner())

    def test_1_scoped_cold_empty_dict_caps_all_candidates(self):
        outcomes = {label: FAIL_OUTCOME for label, _ in BACKENDS}
        outcomes["gtts_fallback"] = PASS_OUTCOME
        target, calls, budgets = self._build_harness(outcomes)
        pref = {}
        res = self._run_with_fake_wait_for(
            target,
            budgets,
            lambda: target(
                "xin chao",
                voice_id="voice-a",
                language_code="vi",
                speed=1.15,
                backend_preference=pref,
            ),
        )
        self.assertEqual((res[0], res[1], res[3]), ("PASS", b"audio", 200))
        self.assertEqual(budgets, [0.8, 0.4, 0.4, 0.4, 1.5])
        self.assertEqual([lbl for lbl, _ in calls], [lbl for lbl, _ in BACKENDS])
        std_kw = {
            "voice_id": "synthetic-male", "voice_style": "male",
            "voice_speed": "1.15", "tts_language_boost": "Vietnamese",
        }
        expected_kwargs = {
            "shopaikey_minimax": std_kw,
            "key4u_minimax": {**std_kw, "allow_admin": True, "allow_confirmed_product": True},
            "direct_minimax": std_kw,
            "edge_tts": {"voice_id": "voice-a"},
            "gtts_fallback": {"language_code": "vi"},
        }
        for lbl, kw in calls:
            self.assertEqual(kw, expected_kwargs[lbl])
        self.assertEqual(pref.get("backend"), "gtts_fallback")
        self.assertIn("revision", pref)
        self.assertIsNotNone(pref["revision"])

    def test_2_legacy_none_and_dict_subclass_retain_default_budgets(self):
        for pref in (None, _DictSubclass()):
            outcomes = {label: FAIL_OUTCOME for label, _ in BACKENDS}
            outcomes["gtts_fallback"] = PASS_OUTCOME
            target, calls, budgets = self._build_harness(outcomes)
            res = self._run_with_fake_wait_for(
                target,
                budgets,
                lambda p=pref: target("xin chao", backend_preference=p),
            )
            self.assertEqual((res[0], res[1], res[3]), ("PASS", b"audio", 200))
            self.assertEqual(budgets, [3.8, 1.2, 1.2, 1.2, 3.5])
            self.assertEqual([lbl for lbl, _ in calls], [lbl for lbl, _ in BACKENDS])

    def test_3_custom_vault_bypasses_wait_for_and_preserves_voice_speed(self):
        first_label = BACKENDS[0][0]
        target, calls, budgets = self._build_harness({first_label: PASS_OUTCOME})
        pref = {}
        res = self._run_with_fake_wait_for(
            target,
            budgets,
            lambda: target(
                "xin chao",
                voice_id="custom-v",
                voice_vault_id="vault-99",
                speed=1.25,
                backend_preference=pref,
            ),
        )
        self.assertEqual((res[0], res[1], res[3]), ("PASS", b"audio", 200))
        self.assertEqual(budgets, [])
        self.assertEqual([lbl for lbl, _ in calls], [first_label])
        self.assertEqual(
            calls[0][1],
            {
                "voice_id": "custom-v", "voice_style": "male",
                "voice_speed": "1.25", "tts_language_boost": "Vietnamese",
            },
        )
        self.assertEqual(pref, {})

    def test_4_preferred_success_keeps_full_budget_and_updates_preference(self):
        for label, expected_budget in (("gtts_fallback", 3.5), ("shopaikey_minimax", 3.8)):
            target, calls, budgets = self._build_harness({label: PASS_OUTCOME})
            old_revision = object()
            pref = {"backend": label, "revision": old_revision}
            res = self._run_with_fake_wait_for(
                target,
                budgets,
                lambda p=pref: target("xin chao", backend_preference=p),
            )
            self.assertEqual((res[0], res[1], res[3]), ("PASS", b"audio", 200))
            self.assertEqual(budgets, [expected_budget])
            self.assertEqual([lbl for lbl, _ in calls], [label])
            self.assertEqual(pref.get("backend"), label)
            self.assertIn("revision", pref)
            self.assertIsNot(pref["revision"], old_revision)

    def test_5_warm_gtts_failure_keeps_full_fallback_budgets_without_duplicates(self):
        outcomes = {label: FAIL_OUTCOME for label, _ in BACKENDS}
        target, calls, budgets = self._build_harness(outcomes)
        pref = {"backend": "gtts_fallback"}
        res = self._run_with_fake_wait_for(
            target,
            budgets,
            lambda: target("xin chao", backend_preference=pref),
        )
        self.assertEqual((res[0], res[1], res[3]), ("FAIL", b"", 0))
        self.assertIsInstance(res[2], str)
        self.assertTrue(res[2])
        expected_order = [
            "gtts_fallback", "shopaikey_minimax", "key4u_minimax",
            "direct_minimax", "edge_tts",
        ]
        self.assertEqual([lbl for lbl, _ in calls], expected_order)
        self.assertEqual(len(calls), len(set(lbl for lbl, _ in calls)))
        self.assertEqual(budgets, [3.5, 3.8, 1.2, 1.2, 1.2])
        self.assertEqual(pref, {})

    def test_6_first_provider_cancelled_error_propagates_without_fallback(self):
        first_label = BACKENDS[0][0]
        target, calls, budgets = self._build_harness(
            {first_label: asyncio.CancelledError(), "gtts_fallback": PASS_OUTCOME}
        )
        pref = {}
        with self.assertRaises(asyncio.CancelledError):
            self._run_with_fake_wait_for(
                target,
                budgets,
                lambda: target("xin chao", backend_preference=pref),
            )
        self.assertEqual([lbl for lbl, _ in calls], [first_label])
        self.assertEqual(budgets, [0.8])
        self.assertEqual(pref, {})


if __name__ == "__main__":
    unittest.main()
