"""Focused real RealtimeASRAdapter tests for explicit Deepgram no-speech handling."""

import asyncio
from pathlib import Path
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import services.realtime_asr_adapter as asr_mod
from services.realtime_asr_adapter import RealtimeASRAdapter
from services.realtime_audio_ingress import SpeechSegment


def _segment(*, is_silence: bool = False, pcm_bytes: bytes = b"\x01\x00" * 320) -> SpeechSegment:
    return SpeechSegment("fixture-seg-asr", 1, 1, 20000, 24000, pcm_bytes, is_silence=is_silence)


def _asr_payload(**overrides) -> dict:
    payload = {"ok": False, "status": "deepgram_empty_transcript", "detail": "empty transcript", "provider": "deepgram", "text": "", "segments": []}
    payload.update(overrides)
    return payload


def _run_adapter(payload: dict, monkeypatch, *, segment: SpeechSegment | None = None):
    monkeypatch.setattr(asr_mod, "_TEST_MOCK_ASR_HANDLER", None)

    async def fake_asr(wav_bytes: bytes, **_kwargs) -> dict:
        assert len(wav_bytes) > 0
        return dict(payload)

    return asyncio.run(RealtimeASRAdapter(asr_primitive=fake_asr).transcribe(segment or _segment(), language="en"))


@pytest.mark.parametrize("raw_text", ["", "   \t\n "], ids=["empty", "whitespace"])
def test_recognized_deepgram_no_speech_returns_ok_empty(raw_text: str, monkeypatch) -> None:
    payload = {"ok": False, "status": "deepgram_empty_transcript", "detail": "empty transcript", "provider": "deepgram", "text": raw_text, "segments": []}
    res = _run_adapter(payload, monkeypatch)
    assert (res.ok, res.text, res.error, res.start_ms, res.end_ms, res.language, res.provider) == (True, "", None, 20000, 24000, "en", "deepgram")


def test_unknown_empty_result_with_ok_true_stays_failed(monkeypatch) -> None:
    res = _run_adapter({"ok": True, "status": "unknown_empty_status", "detail": "", "provider": "deepgram", "text": "", "segments": []}, monkeypatch)
    assert res.ok is False and res.text == ""


@pytest.mark.parametrize(
    "status,detail",
    [("deepgram_auth_error", "invalid api key"), ("quota_exceeded", "empty transcript"), ("network_timeout", "request timed out"), ("provider_error", "upstream 502")],
    ids=["auth", "quota", "timeout", "provider_502"],
)
def test_real_asr_failure_statuses_remain_failed(status: str, detail: str, monkeypatch) -> None:
    res = _run_adapter(_asr_payload(status=status, detail=detail), monkeypatch)
    assert res.ok is False and res.text == "" and bool(res.error)


@pytest.mark.parametrize(
    "overrides",
    [{"detail": "bad gateway"}, {"detail": ""}, {"text": "hello"}, {"provider": "key4u"}],
    ids=["bad_detail", "empty_detail", "nonempty_text", "other_provider"],
)
def test_contradictory_no_speech_variants_stay_failed(overrides: dict, monkeypatch) -> None:
    res = _run_adapter(_asr_payload(**overrides), monkeypatch)
    assert res.ok is False


def test_normal_nonempty_transcript_succeeds(monkeypatch) -> None:
    res = _run_adapter({"ok": True, "status": "ok", "provider": "deepgram", "text": "Spoken cue text.", "language": "en", "segments": []}, monkeypatch)
    assert (res.ok, res.text, res.error, res.provider, res.start_ms, res.end_ms) == (True, "Spoken cue text.", None, "deepgram", 20000, 24000)


def test_vad_silence_exception_and_no_provider_controls(monkeypatch) -> None:
    monkeypatch.setattr(asr_mod, "_TEST_MOCK_ASR_HANDLER", None)
    monkeypatch.setattr(asr_mod, "_CANONICAL_ASR_PRIMITIVE", None)
    for mod_name in ("bot", "__main__"):
        if mod_name in sys.modules:
            monkeypatch.delattr(sys.modules[mod_name], "asr_transcribe_audio", raising=False)

    calls = []

    async def failing_asr(_wav_bytes: bytes, **_kwargs) -> dict:
        calls.append(1)
        raise RuntimeError("asr_network_boom")

    res_vad = asyncio.run(RealtimeASRAdapter(asr_primitive=failing_asr).transcribe(_segment(is_silence=True, pcm_bytes=b""), language="en"))
    assert res_vad.ok is True and res_vad.text == "" and res_vad.provider == "vad_silence" and calls == []
    res_err = asyncio.run(RealtimeASRAdapter(asr_primitive=failing_asr).transcribe(_segment(), language="en"))
    assert res_err.ok is False and res_err.error == "asr_network_boom"
    res_none = asyncio.run(RealtimeASRAdapter().transcribe(_segment(), language="en"))
    assert res_none.ok is False and res_none.error == "no_asr_provider_configured" and res_none.provider == "none"
