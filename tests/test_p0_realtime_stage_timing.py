"""Real realtime-route diagnostics must be measured, private and behavior-neutral."""
import asyncio
import base64
import logging
from types import SimpleNamespace

import pytest

from services import copyfast_realtime_translate as realtime
from services.realtime_asr_adapter import RealtimeASRResult
from services.realtime_translation_adapter import RealtimeTranslationResult
from services.realtime_tts_adapter import RealtimeTTSResult
from services.realtime_voice_resolution import ResolvedVoice


@pytest.mark.parametrize(
    "mode,ticks,expected_stages,expected_types",
    [
        ("CAPTION_ONLY", [10.0, 10.8], (800.0, 0.0, 0.0, 800.0), ["stt.final"]),
        ("CAPTION_TRANSLATE", [10.0, 10.8, 11.0], (800.0, 200.0, 0.0, 1000.0),
         ["stt.final", "translation.final"]),
        ("LIVE_DUB_BILINGUAL", [10.0, 10.8, 11.0, 13.6], (800.0, 200.0, 2600.0, 3600.0),
         ["stt.final", "translation.final", "tts.audio"]),
        ("LIVE_DUB", [10.0, 10.8, 11.0, 13.6], (800.0, 200.0, 2600.0, 3600.0),
         ["stt.final", "translation.final", "tts.audio"]),
        ("private-mode-must-not-be-logged", [10.0, 10.8], (800.0, 0.0, 0.0, 800.0),
         ["stt.final"]),
    ],
)
def test_realtime_route_measures_each_stage_without_exposing_payload(
    monkeypatch, caplog, mode, ticks, expected_stages, expected_types,
):
    tick_iter = iter(ticks)
    monkeypatch.setattr(realtime.time, "perf_counter", lambda: next(tick_iter))
    monkeypatch.setattr(realtime, "verify_internal_realtime_bridge_auth",
                        lambda **kwargs: (True, "", 200))
    monkeypatch.setattr(
        realtime.RealtimeVoiceResolver, "resolve",
        lambda *args, **kwargs: ResolvedVoice(
            voice_id="vi-VN-NamMinhNeural", provider="test", gender="male", language_code="vi",
        ),
    )

    async def asr(self, segment, language="auto"):
        return RealtimeASRResult(True, "private-source-text", 0, 4000, language="en")

    async def translate(self, text, target_language=None):
        return RealtimeTranslationResult(True, text, "private-translated-text", "vi")

    async def synthesize(self, text, voice):
        return RealtimeTTSResult(True, "cHJpdmF0ZS1hdWRpbw==", 1500)

    monkeypatch.setattr(realtime.RealtimeASRAdapter, "transcribe", asr)
    monkeypatch.setattr(realtime.RealtimeTranslationAdapter, "translate", translate)
    monkeypatch.setattr(realtime.RealtimeTTSAdapter, "synthesize", synthesize)
    request = realtime.ProcessChunkRequest(
        session_id="private-session-id", actor_id="private-actor-id",
        sequence=20, segment_id="private-segment-id",
        pcm_bytes_b64=base64.b64encode(b"\x01\x00" * 320).decode(),
        start_ms=2000, end_ms=6000, source_language="en", target_language="vi",
        mode=mode,
    )
    caplog.set_level(logging.INFO, logger=realtime.__name__)
    result = asyncio.run(realtime.internal_process_realtime_chunk(
        request, SimpleNamespace(headers={}),
    ))
    assert result["ok"] is True
    assert [event["type"] for event in result["events"]] == expected_types
    assert result["events"][0]["source_text"] == "private-source-text"
    if "translation.final" in expected_types:
        assert result["events"][1]["translated_text"] == "private-translated-text"
    if "tts.audio" in expected_types:
        assert result["events"][2]["audio_b64"] == "cHJpdmF0ZS1hdWRpbw=="

    logs = [record.getMessage() for record in caplog.records
            if record.getMessage().startswith("realtime_stage_timing ")]
    assert len(logs) == 1, "real route must emit one redacted stage timing record"
    fields = dict(item.split("=", 1) for item in logs[0].split()[1:])
    assert fields["mode"] == (mode if mode != "private-mode-must-not-be-logged" else "UNKNOWN")
    assert float(fields["audio_ms"]) == 4000.0
    for key, expected in zip(("asr_ms", "translation_ms", "tts_ms", "total_ms"), expected_stages):
        assert float(fields[key]) == pytest.approx(expected)
    assert set(fields) == {"mode", "audio_ms", "asr_ms", "translation_ms", "tts_ms", "total_ms"}
    assert "private" not in logs[0]
    assert request.pcm_bytes_b64 not in logs[0]


def test_realtime_auth_denial_never_reaches_stage_measurement(monkeypatch, caplog):
    monkeypatch.setattr(realtime, "verify_internal_realtime_bridge_auth",
                        lambda **kwargs: (False, "TEST_DENIED", 401))

    def forbidden_clock():
        raise AssertionError("denied request must not execute measured stages")

    monkeypatch.setattr(realtime.time, "perf_counter", forbidden_clock)
    request = realtime.ProcessChunkRequest(
        session_id="private-session", actor_id="private-actor", sequence=1,
        segment_id="private-segment", pcm_bytes_b64="",
    )
    caplog.set_level(logging.INFO, logger=realtime.__name__)
    with pytest.raises(realtime.HTTPException) as error:
        asyncio.run(realtime.internal_process_realtime_chunk(
            request, SimpleNamespace(headers={}),
        ))
    assert error.value.status_code == 401
    assert not any(record.getMessage().startswith("realtime_stage_timing ")
                   for record in caplog.records)
