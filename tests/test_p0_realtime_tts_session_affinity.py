"""Actual streaming route/adapter/canonical primitive must reuse only scoped success."""
import asyncio
import base64
import json

import pytest

from services import realtime_tts_adapter as tts
from test_p0_realtime_early_events import (
    REAL_TTS, adapters, chunk_request, open_stream,
)
from test_p0_realtime_tts_attempt_trace import (
    BACKENDS, MemoryLogger, _load_target,
)

@pytest.fixture(autouse=True)
def isolated_preferences(monkeypatch):
    if hasattr(tts, "_BACKEND_PREFERENCES"):
        monkeypatch.setattr(tts, "_BACKEND_PREFERENCES", tts.ScopedPreferenceCache())


def setup_canonical(monkeypatch, outcomes=None):
    calls = []
    outcomes = outcomes or {}
    primitives = {}
    for label, name in BACKENDS:
        async def primitive(*args, _label=label, **kwargs):
            calls.append(_label)
            result = outcomes.get(_label)
            if callable(result):
                result = result()
            if isinstance(result, BaseException):
                raise result
            return result or (
                ("PASS", b"audio", "ok", 200) if _label == "gtts_fallback"
                else ("FAIL", b"", "test-failure", 503))
        primitives[name] = primitive
    canonical = _load_target(MemoryLogger(), primitives)
    monkeypatch.setattr(tts, "get_canonical_tts_primitive", lambda: canonical)
    monkeypatch.setattr(tts.RealtimeTTSAdapter, "synthesize", REAL_TTS)
    return calls


async def process(**kwargs):
    stream = await open_stream(chunk_request(**kwargs))
    records = [json.loads(line) async for line in stream]
    assert records[-1]["type"] == "chunk.complete"
    assert base64.b64decode(records[-2]["audio_b64"]) == b"audio"


def test_next_chunk_reuses_success_instead_of_repeating_failed_candidates(monkeypatch, adapters):
    calls = setup_canonical(monkeypatch)

    async def run():
        await process(session_id="affinity-owner-one")
        assert calls == [item[0] for item in BACKENDS]
        calls.clear()
        await process(session_id="affinity-owner-one", sequence=40, segment_id="next")
        assert calls == ["gtts_fallback"], "second chunk repeated known failed candidates"
    asyncio.run(run())


@pytest.mark.parametrize("changed", [
    {"session_id": "different-session"},
    {"actor_id": "different-actor"},
    {"target_language": "en"},
    {"gender_preference": "female"},
])
def test_affinity_never_leaks_across_session_actor_or_resolved_voice(
    monkeypatch, adapters, changed,
):
    from services import copyfast_realtime_translate as rt
    from services.realtime_voice_resolution import ResolvedVoice
    monkeypatch.setattr(rt.RealtimeVoiceResolver, "resolve", lambda *args, **kwargs: ResolvedVoice(
        voice_id="voice-" + kwargs["target_language"] + "-" + kwargs["gender_preference"],
        provider="test", gender=kwargs["gender_preference"],
        language_code=kwargs["target_language"]))
    calls = setup_canonical(monkeypatch)

    async def run():
        await process(session_id="isolation-base")
        calls.clear()
        data = {"session_id": "isolation-base", **changed}
        await process(**data)
        assert calls == [item[0] for item in BACKENDS]
    asyncio.run(run())


def test_failed_preference_recovers_in_canonical_order_without_duplicate(monkeypatch, adapters):
    state = {"fail_preferred": False}
    calls = setup_canonical(monkeypatch, {
        "shopaikey_minimax": lambda: (
            ("PASS", b"audio", "recovered", 200) if state["fail_preferred"]
            else ("FAIL", b"", "initial-failure", 503)),
        "gtts_fallback": lambda: (
            ("FAIL", b"", "new-failure", 503) if state["fail_preferred"]
            else ("PASS", b"audio", "ok", 200)),
    })

    async def run():
        await process(session_id="recovery-one")
        state["fail_preferred"] = True
        calls.clear()
        await process(session_id="recovery-one", sequence=40)
        assert calls == ["gtts_fallback", "shopaikey_minimax"]
        calls.clear()
        await process(session_id="recovery-one", sequence=60)
        assert calls == ["shopaikey_minimax"]
    asyncio.run(run())
