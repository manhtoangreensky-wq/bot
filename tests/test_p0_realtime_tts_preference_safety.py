"""Session affinity must never poison another voice or turn cancellation into fallback."""
import asyncio
from types import SimpleNamespace

import pytest

from services import copyfast_realtime_translate as rt
from services import realtime_tts_adapter as tts
from services.realtime_voice_resolution import ResolvedVoice
from test_p0_realtime_early_events import adapters, chunk_request
from test_p0_realtime_tts_session_affinity import (
    isolated_preferences, process, setup_canonical,
)
from test_p0_realtime_tts_attempt_trace import BACKENDS, MemoryLogger, _load_target


@pytest.mark.parametrize("field,value", [
    ("voice_id", "other-voice"), ("provider", "other-provider"),
    ("language_code", "en"), ("gender", "female"), ("speed", 1.2),
])
def test_each_resolved_voice_field_independently_separates_affinity(
    monkeypatch, adapters, isolated_preferences, field, value,
):
    current = dict(voice_id="same-voice", provider="same-provider",
                   language_code="vi", gender="male", speed=1.0)
    monkeypatch.setattr(rt.RealtimeVoiceResolver, "resolve",
                        lambda *args, **kwargs: ResolvedVoice(**current))
    calls = setup_canonical(monkeypatch)

    async def run():
        await process(session_id="voice-field-" + field)
        current[field] = value
        calls.clear()
        await process(session_id="voice-field-" + field, sequence=40)
        assert calls == [item[0] for item in BACKENDS]
    asyncio.run(run())


def test_legacy_json_and_no_scope_remain_cold(monkeypatch, adapters, isolated_preferences):
    calls = setup_canonical(monkeypatch)

    async def run():
        await process(session_id="legacy-one")
        calls.clear()
        result = await rt.internal_process_realtime_chunk(
            chunk_request(session_id="legacy-one", stream_events=False),
            SimpleNamespace(headers={}))
        assert result["ok"] is True
        assert calls == [item[0] for item in BACKENDS]
        calls.clear()
        voice = ResolvedVoice("voice", "test", "male", "vi")
        adapter = tts.RealtimeTTSAdapter()
        assert (await adapter.synthesize("first", voice)).ok
        assert (await adapter.synthesize("second", voice)).ok
        assert calls == [item[0] for item in BACKENDS] * 2
    asyncio.run(run())


def test_custom_vault_bypasses_affinity_at_adapter_and_primitive(monkeypatch, isolated_preferences):
    received = []

    async def primitive(text, *, voice_id, backend_preference=None, **kwargs):
        received.append(backend_preference)
        return "PASS", b"audio", "shopaikey_minimax:ok", 200

    voice = ResolvedVoice("custom-voice", "voice_vault", "female", "vi",
                          voice_vault_id=" vault ")
    result = asyncio.run(tts.RealtimeTTSAdapter(
        tts_primitive=primitive, session_scope=("owner", "custom")).synthesize("text", voice))
    assert result.ok and received == [None]
    calls = []
    primitives = {}
    for label, name in BACKENDS:
        async def failed(*args, _label=label, **kwargs):
            calls.append((_label, kwargs))
            return "FAIL", b"", "failed", 503
        primitives[name] = failed
    canonical = _load_target(MemoryLogger(), primitives)
    prefs = {"backend": "gtts_fallback", "revision": object()}
    result = asyncio.run(canonical(
        "text", voice_id="custom-voice", voice_vault_id=" vault ",
        speed=1.25, gender="female", backend_preference=prefs))
    assert result[0] == "FAIL"
    assert [row[0] for row in calls] == [item[0] for item in BACKENDS[:3]]
    assert all(row[1]["voice_id"] == "custom-voice" and row[1]["voice_speed"] == "1.25"
               for row in calls)
    assert prefs["backend"] == "gtts_fallback"


def test_generic_kwargs_primitive_gets_no_new_preference_argument(isolated_preferences):
    received = []

    async def primitive(text, **kwargs):
        received.append(kwargs)
        return "PASS", b"audio", "ok", 200

    voice = ResolvedVoice("voice", "test", "male", "vi")
    result = asyncio.run(tts.RealtimeTTSAdapter(
        tts_primitive=primitive, session_scope=("owner", "generic")).synthesize("text", voice))
    assert result.ok and len(received) == 1
    assert "backend_preference" not in received[0]


def test_unavailable_optional_cache_does_not_break_synthesis(monkeypatch, isolated_preferences):
    class BrokenCache:
        def get(self, key):
            raise RuntimeError("synthetic cache unavailable")

    monkeypatch.setattr(tts, "_BACKEND_PREFERENCES", BrokenCache())
    received = []

    async def primitive(text, *, voice_id, backend_preference=None, **kwargs):
        received.append(backend_preference)
        return "PASS", b"audio", "ok", 200

    result = asyncio.run(tts.RealtimeTTSAdapter(
        tts_primitive=primitive, session_scope=("owner", "cache-failure")).synthesize(
            "text", ResolvedVoice("voice", "test", "male", "vi")))
    assert result.ok and received == [None]


def test_warm_preferred_cancellation_propagates_without_fallback_or_state_change():
    calls, primitives = [], {}
    gate = asyncio.Event()
    for label, name in BACKENDS:
        async def primitive(*args, _label=label, **kwargs):
            calls.append(_label)
            gate.set()
            await asyncio.Event().wait()
        primitives[name] = primitive
    canonical = _load_target(MemoryLogger(), primitives)
    prefs = {"backend": "gtts_fallback", "revision": object()}
    revision = prefs["revision"]

    async def run():
        task = asyncio.create_task(canonical("text", backend_preference=prefs))
        await asyncio.wait_for(gate.wait(), 0.5)
        task.cancel()
        with pytest.raises(asyncio.CancelledError):
            await task
    asyncio.run(run())
    assert calls == ["gtts_fallback"]
    assert prefs == {"backend": "gtts_fallback", "revision": revision}


@pytest.mark.parametrize("second_success", ["gtts_fallback", "shopaikey_minimax"])
def test_delayed_failure_cannot_clear_concurrently_newer_success(second_success):
    async def run():
        entered, release = asyncio.Event(), asyncio.Event()
        counts = {}
        primitives = {}
        for label, name in BACKENDS:
            async def primitive(*args, _label=label, **kwargs):
                counts[_label] = counts.get(_label, 0) + 1
                if _label == "gtts_fallback" and counts[_label] == 1:
                    entered.set()
                    await release.wait()
                elif _label == second_success and (
                        _label == "gtts_fallback" or counts[_label] == 1):
                    return "PASS", b"audio", "new-success", 200
                return "FAIL", b"", "failed", 503
            primitives[name] = primitive
        canonical = _load_target(MemoryLogger(), primitives)
        prefs = {"backend": "gtts_fallback", "revision": object()}
        first = asyncio.create_task(canonical("old", backend_preference=prefs))
        await asyncio.wait_for(entered.wait(), 0.5)
        second = await canonical("new", backend_preference=prefs)
        assert second[0] == "PASS" and prefs["backend"] == second_success
        revision = prefs["revision"]
        release.set()
        assert (await first)[0] == "FAIL"
        assert prefs["backend"] == second_success and prefs["revision"] is revision
    asyncio.run(run())


def test_actual_cache_expiry_lru_and_detached_references():
    now = [0.0]
    cache = tts.ScopedPreferenceCache(2, 10, lambda: now[0])
    first, second = cache.get("one"), cache.get("two")
    assert first is cache.get("one") and first is not second
    cache.get("three")
    fresh = cache.get("two")
    second["backend"] = "late"
    assert fresh == {}
    now[0] = 10
    replacement = cache.get("two")
    fresh["backend"] = "late"
    assert replacement == {} and replacement is not fresh
    now[0] = 9
    assert cache.get("two") is not replacement
    assert len(cache._entries) == 1
