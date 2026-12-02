"""Route-stream regressions for recognized no-speech completion using real adapters."""

import asyncio
import base64
import json
from pathlib import Path
import sys
from types import SimpleNamespace

from fastapi.responses import StreamingResponse
import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import services.copyfast_realtime_translate as realtime
import services.realtime_asr_adapter as asr_mod
import services.realtime_translation_adapter as trans_mod
import services.realtime_tts_adapter as tts_mod
from services.realtime_asr_adapter import RealtimeASRAdapter
from services.realtime_audio_ingress import SpeechSegment


def _chunk_request(**overrides) -> realtime.ProcessChunkRequest:
    data = dict(
        session_id="fixture-session",
        actor_id="fixture-actor",
        sequence=20,
        segment_id="fixture-segment",
        start_ms=20000,
        end_ms=24000,
        pcm_bytes_b64=base64.b64encode(b"\x01\x00" * 320).decode(),
        source_language="en",
        target_language="vi",
        mode="LIVE_DUB_BILINGUAL",
        stream_events=True,
    )
    data.update(overrides)
    return realtime.ProcessChunkRequest(**data)


async def _collect_stream(req: realtime.ProcessChunkRequest) -> list[dict]:
    response = await asyncio.wait_for(realtime.internal_process_realtime_chunk(req, SimpleNamespace(headers={})), 0.5)
    assert isinstance(response, StreamingResponse)
    assert response.media_type == "application/x-ndjson"
    events: list[dict] = []
    async for chunk in response.body_iterator:
        text = chunk.decode("utf-8") if isinstance(chunk, (bytes, bytearray)) else str(chunk)
        for line in text.splitlines():
            if line.strip():
                events.append(json.loads(line))
    return events


def _forbid_resolution(stage: str):
    def _fail(*_args, **_kwargs):
        raise AssertionError(f"unexpected {stage} provider resolution")
    return _fail


@pytest.fixture
def isolated_route(monkeypatch):
    monkeypatch.setattr(asr_mod, "_TEST_MOCK_ASR_HANDLER", None)
    monkeypatch.setattr(trans_mod, "get_canonical_translation_primitive", _forbid_resolution("translation"))
    monkeypatch.setattr(tts_mod, "get_canonical_tts_primitive", _forbid_resolution("tts"))
    monkeypatch.setattr(realtime, "verify_internal_realtime_bridge_auth", lambda **_kwargs: (True, "OK", 200))
    voice = SimpleNamespace(validation_status="valid", error_code=None, provider="deepgram", voice_id="default", language="vi", speed=1.2)
    monkeypatch.setattr(realtime, "RealtimeVoiceResolver", lambda: SimpleNamespace(resolve=lambda **_kwargs: voice))


def test_recognized_no_speech_stream_completes_without_chunk_error(isolated_route, monkeypatch) -> None:
    async def fake_asr(_wav_bytes: bytes, **_kwargs) -> dict:
        return {"ok": False, "status": "deepgram_empty_transcript", "detail": "empty transcript", "provider": "deepgram", "text": "", "segments": []}

    monkeypatch.setattr(asr_mod, "_CANONICAL_ASR_PRIMITIVE", fake_asr)
    events = asyncio.run(_collect_stream(_chunk_request()))
    assert [ev["type"] for ev in events] == ["stt.final", "translation.final", "tts.audio", "chunk.complete"]
    assert events[0]["source_text"] == "" and events[0]["language"] == "en"
    assert events[1]["source_text"] == "" and events[1]["translated_text"] == ""
    assert events[2]["audio_b64"] == "" and events[3]["ok"] is True


@pytest.mark.parametrize(
    "payload",
    [
        {"ok": False, "status": "deepgram_auth_error", "detail": "invalid api key", "provider": "deepgram", "text": "", "segments": []},
        {"ok": True, "status": "unknown_empty_status", "detail": "", "provider": "deepgram", "text": "", "segments": []},
    ],
    ids=["auth_failure", "unknown_empty_ok_true"],
)
def test_empty_asr_failure_controls_emit_only_chunk_error(payload: dict, isolated_route, monkeypatch) -> None:
    async def fake_asr(_wav_bytes: bytes, **_kwargs) -> dict:
        return dict(payload)

    monkeypatch.setattr(asr_mod, "_CANONICAL_ASR_PRIMITIVE", fake_asr)
    events = asyncio.run(_collect_stream(_chunk_request(sequence=21, segment_id="fixture-seg-err")))
    assert [ev["type"] for ev in events] == ["chunk.error"]
    assert events[0]["ok"] is False and events[0]["error_code"] == "REALTIME_PROCESSING_FAILED"


def test_normal_transcript_remains_observable_after_recognized_no_speech(isolated_route, monkeypatch) -> None:
    queue = [
        {"ok": False, "status": "deepgram_empty_transcript", "detail": "empty transcript", "provider": "deepgram", "text": "", "segments": []},
        {"ok": True, "status": "ok", "provider": "deepgram", "text": "Confirmed speech after silence.", "language": "en", "segments": []},
        {"ok": False, "status": "deepgram_empty_transcript", "detail": "empty transcript", "provider": "deepgram", "text": "", "segments": []},
        {"ok": True, "status": "ok", "provider": "deepgram", "text": "Next spoken route cue.", "language": "en", "segments": []},
    ]

    async def fake_asr(_wav_bytes: bytes, **_kwargs) -> dict:
        return dict(queue.pop(0))

    monkeypatch.setattr(asr_mod, "_CANONICAL_ASR_PRIMITIVE", fake_asr)
    adapter = RealtimeASRAdapter()
    res1 = asyncio.run(adapter.transcribe(SpeechSegment("s1", 1, 1, 20000, 24000, b"\x01\x00" * 320, is_silence=False), language="en"))
    res2 = asyncio.run(adapter.transcribe(SpeechSegment("s2", 2, 2, 24000, 28000, b"\x01\x00" * 320, is_silence=False), language="en"))
    assert res1.ok is True and res1.text == "" and res1.provider == "deepgram"
    assert res2.ok is True and res2.text == "Confirmed speech after silence."

    ev1 = asyncio.run(_collect_stream(_chunk_request(sequence=22, segment_id="fixture-seg-1")))
    ev2 = asyncio.run(_collect_stream(_chunk_request(sequence=23, segment_id="fixture-seg-2", mode="CAPTION_ONLY")))
    assert [ev["type"] for ev in ev1] == ["stt.final", "translation.final", "tts.audio", "chunk.complete"]
    assert [ev["type"] for ev in ev2] == ["stt.final", "chunk.complete"]
    assert ev2[0]["source_text"] == "Next spoken route cue." and ev2[1]["ok"] is True
