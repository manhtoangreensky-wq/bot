"""Exercise canonical recovery with real timers and provider-free audio."""
import asyncio

import pytest

from test_p0_realtime_tts_attempt_trace import (
    BACKENDS, MemoryLogger, _load_target, _parse_attempt_events,
)

FAIL = ("FAIL", b"", "synthetic-failure", 503)
EDGE_AUDIO = ("PASS", b"edge-audio-after-600ms", "recovered", 200)
GTTS_AUDIO = ("PASS", b"gtts-learned-audio", "learned", 200)


class DictSubclass(dict):
    pass


def make_target(outcomes):
    calls = []
    primitives = {}
    logger = MemoryLogger()
    for label, name in BACKENDS:
        async def primitive(*args, _label=label, **kwargs):
            calls.append((_label, args, kwargs))
            outcome = outcomes.get(_label, FAIL)
            if callable(outcome):
                outcome = await outcome()
            if isinstance(outcome, BaseException):
                raise outcome
            return outcome

        primitives[name] = primitive
    return _load_target(logger, primitives), calls, logger


def test_learned_gtts_failure_recovers_edge_audio_ready_after_600ms():
    # Reapplying cold caps after learning affinity cancels this valid recovery.
    state = {"warm": False, "edge_cancelled": False}

    async def edge():
        if not state["warm"]:
            return FAIL
        try:
            await asyncio.sleep(0.6)
        except asyncio.CancelledError:
            state["edge_cancelled"] = True
            raise
        return EDGE_AUDIO

    async def gtts():
        return FAIL if state["warm"] else GTTS_AUDIO

    target, calls, logger = make_target({"edge_tts": edge, "gtts_fallback": gtts})
    preference = {}

    async def run():
        assert await target("learn affinity", backend_preference=preference) == (
            "PASS", b"gtts-learned-audio", "gtts_fallback:learned", 200,
        )
        assert preference["backend"] == "gtts_fallback"
        learned_revision = preference["revision"]
        state["warm"] = True
        calls.clear()
        logger.messages.clear()
        started = asyncio.get_running_loop().time()
        result = await target("recover warm session", backend_preference=preference)
        elapsed = asyncio.get_running_loop().time() - started
        assert result == (
            "PASS", b"edge-audio-after-600ms", "edge_tts:recovered", 200,
        )
        assert elapsed >= 0.55
        assert not state["edge_cancelled"]
        assert preference["backend"] == "edge_tts"
        assert preference["revision"] is not learned_revision

    asyncio.run(run())
    assert [label for label, _, _ in calls] == [
        "gtts_fallback", "shopaikey_minimax", "key4u_minimax",
        "direct_minimax", "edge_tts",
    ]
    assert [(label, outcome) for label, outcome, _, _ in
            _parse_attempt_events(logger.messages)] == [
        ("gtts_fallback", "failed"), ("shopaikey_minimax", "failed"),
        ("key4u_minimax", "failed"), ("direct_minimax", "failed"),
        ("edge_tts", "pass"),
    ]


@pytest.mark.parametrize("preference", [
    {}, {"backend": "unknown"}, {"backend": 7},
    {"backend": ["edge_tts"]},
])
def test_cold_or_invalid_affinity_still_cancels_slow_edge(preference):
    state = {"cancelled": False}

    async def edge():
        try:
            await asyncio.sleep(0.6)
        except asyncio.CancelledError:
            state["cancelled"] = True
            raise
        return EDGE_AUDIO

    target, calls, logger = make_target({
        "edge_tts": edge, "gtts_fallback": GTTS_AUDIO,
    })
    result = asyncio.run(target("cold session", backend_preference=preference))
    assert result == ("PASS", b"gtts-learned-audio", "gtts_fallback:learned", 200)
    assert state["cancelled"]
    assert [label for label, _, _ in calls] == [label for label, _ in BACKENDS]
    assert preference["backend"] == "gtts_fallback"
    assert ("edge_tts", "timeout") in [
        (label, outcome) for label, outcome, _, _ in
        _parse_attempt_events(logger.messages)
    ]


@pytest.mark.parametrize("preference", [None, DictSubclass({"backend": "gtts_fallback"})])
def test_legacy_preferences_keep_edge_recovery_and_original_order(preference):
    async def edge():
        await asyncio.sleep(0.6)
        return EDGE_AUDIO

    target, calls, _ = make_target({"edge_tts": edge})
    result = asyncio.run(target("legacy session", backend_preference=preference))
    assert result == ("PASS", b"edge-audio-after-600ms", "edge_tts:recovered", 200)
    assert [label for label, _, _ in calls] == [
        "shopaikey_minimax", "key4u_minimax", "direct_minimax", "edge_tts",
    ]
    if preference is not None:
        assert preference == {"backend": "gtts_fallback"}


def test_custom_vault_still_bypasses_cold_caps_and_affinity():
    async def primary():
        await asyncio.sleep(0.9)
        return ("PASS", b"custom-vault-audio", "custom", 200)

    target, calls, _ = make_target({"shopaikey_minimax": primary})
    preference = {"backend": "gtts_fallback"}
    result = asyncio.run(target(
        "vault session", voice_id="custom-v", voice_vault_id="vault-test",
        speed=1.25, backend_preference=preference,
    ))
    assert result == ("PASS", b"custom-vault-audio", "shopaikey_minimax:custom", 200)
    assert calls == [("shopaikey_minimax", ("vault session",), {
        "voice_id": "custom-v", "voice_style": "male",
        "voice_speed": "1.25", "tts_language_boost": "Vietnamese",
    })]
    assert preference == {"backend": "gtts_fallback"}


def test_warm_cancellation_propagates_without_attempting_fallbacks():
    async def run():
        entered = asyncio.Event()
        cancelled = asyncio.Event()

        async def preferred():
            entered.set()
            try:
                await asyncio.sleep(30)
            except asyncio.CancelledError:
                cancelled.set()
                raise

        target, calls, _ = make_target({"gtts_fallback": preferred})
        revision = object()
        preference = {"backend": "gtts_fallback", "revision": revision}
        task = asyncio.create_task(target("cancel warm", backend_preference=preference))
        await asyncio.wait_for(entered.wait(), timeout=1)
        task.cancel()
        with pytest.raises(asyncio.CancelledError):
            await task
        assert cancelled.is_set()
        assert [label for label, _, _ in calls] == ["gtts_fallback"]
        assert preference == {"backend": "gtts_fallback", "revision": revision}

    asyncio.run(run())


def test_warm_all_empty_audio_fails_once_per_backend_and_clears_affinity():
    target, calls, _ = make_target({
        label: ("PASS", b"", "empty-audio", 200) for label, _ in BACKENDS
    })
    preference = {"backend": "gtts_fallback", "revision": object()}
    result = asyncio.run(target("no audio", backend_preference=preference))
    assert (result[0], result[1], result[3]) == ("FAIL", b"", 0)
    assert result[2]
    assert [label for label, _, _ in calls] == [
        "gtts_fallback", "shopaikey_minimax", "key4u_minimax",
        "direct_minimax", "edge_tts",
    ]
    assert preference == {}
