"""Anonymous realtime-only outcome label; canonical behavior must not change."""
import asyncio
import base64
import logging

import pytest

import services.realtime_tts_adapter as tts
from services.realtime_voice_resolution import ResolvedVoice


def voice():
    return ResolvedVoice(
        voice_id="private-voice", provider="voice_vault", gender="female",
        language_code="vi", voice_vault_id="private-vault", speed=1.1)


def rows(caplog):
    return [record.getMessage() for record in caplog.records
            if record.name == tts.__name__ and record.getMessage().startswith("realtime_tts_backend ")]


@pytest.mark.parametrize("label", [
    "shopaikey_minimax", "key4u_minimax", "direct_minimax", "edge_tts", "gtts_fallback",
])
def test_success_logs_only_allowlisted_label_and_preserves_exact_call_output(label, caplog):
    calls = []

    async def primitive(text, **kwargs):
        calls.append((text, kwargs))
        return "PASS", b"retained-synthetic-audio", label + ":PRIVATE_SECRET_DETAIL", 200

    caplog.set_level(logging.INFO, logger=tts.__name__)
    result = asyncio.run(tts.RealtimeTTSAdapter(tts_primitive=primitive).synthesize(
        "PRIVATE_TEXT", voice()))
    assert rows(caplog) == [f"realtime_tts_backend backend={label} audio=1"]
    assert "PRIVATE_SECRET_DETAIL" not in caplog.text
    assert "PRIVATE_TEXT" not in caplog.text
    assert "private-voice" not in caplog.text and "private-vault" not in caplog.text
    assert calls == [("PRIVATE_TEXT", {
        "voice_id": "private-voice", "gender": "female", "language_code": "vi",
        "voice_vault_id": "private-vault", "speed": 1.1,
    })]
    assert result.ok is True and result.provider == "voice_vault"
    assert base64.b64decode(result.audio_base64) == b"retained-synthetic-audio"
    assert result.duration_ms == 1500 and result.format == "mp3" and result.error is None


@pytest.mark.parametrize("detail", [
    "SECRET_TOKEN", "edge_tts=PRIVATE_DETAIL", "shopaikey_minimax\nPRIVATE_DETAIL:leak",
])
def test_unknown_or_adversarial_label_never_logs_raw_detail(detail, caplog):
    async def primitive(text, **kwargs):
        return "PASS", b"audio", detail, 200

    caplog.set_level(logging.INFO, logger=tts.__name__)
    result = asyncio.run(tts.RealtimeTTSAdapter(tts_primitive=primitive).synthesize("text", voice()))
    assert result.ok is True
    assert rows(caplog) == ["realtime_tts_backend backend=unknown audio=1"]
    assert detail not in caplog.text


def test_failed_tuple_retains_error_and_has_no_successful_backend_attribution(caplog):
    async def primitive(text, **kwargs):
        return "FAIL", b"", "edge_tts:PRIVATE_FAILURE", 503

    caplog.set_level(logging.INFO, logger=tts.__name__)
    result = asyncio.run(tts.RealtimeTTSAdapter(tts_primitive=primitive).synthesize("text", voice()))
    assert result.ok is False and result.audio_base64 is None
    assert result.error == "edge_tts:PRIVATE_FAILURE"
    assert rows(caplog) == ["realtime_tts_backend backend=unknown audio=0"]
    assert "PRIVATE_FAILURE" not in caplog.text


def test_dict_result_preserves_duration_without_guessing_backend(caplog):
    async def primitive(text, **kwargs):
        return {"ok": True, "audio_bytes": b"audio", "duration_seconds": 2.25,
                "provider": "PRIVATE_PROVIDER"}

    caplog.set_level(logging.INFO, logger=tts.__name__)
    result = asyncio.run(tts.RealtimeTTSAdapter(tts_primitive=primitive).synthesize("text", voice()))
    assert result.ok is True and result.duration_ms == 2250 and result.provider == "voice_vault"
    assert rows(caplog) == ["realtime_tts_backend backend=unknown audio=1"]
    assert "PRIVATE_PROVIDER" not in caplog.text


def test_logging_failure_cannot_turn_existing_success_into_synthesis_failure(monkeypatch):
    calls = []

    async def primitive(text, **kwargs):
        calls.append(text)
        return "PASS", b"audio", "edge_tts:retained", 200

    def broken_logger(*args, **kwargs):
        raise RuntimeError("logger unavailable")

    monkeypatch.setattr(tts.logger, "info", broken_logger)
    result = asyncio.run(tts.RealtimeTTSAdapter(tts_primitive=primitive).synthesize("text", voice()))
    assert result.ok is True and base64.b64decode(result.audio_base64) == b"audio"
    assert calls == ["text"]


def test_noop_and_invalid_voice_never_call_primitive_or_emit_backend(caplog):
    async def forbidden(*args, **kwargs):
        pytest.fail("Noop or invalid voice must not invoke provider")

    caplog.set_level(logging.INFO, logger=tts.__name__)
    adapter = tts.RealtimeTTSAdapter(tts_primitive=forbidden)
    empty = asyncio.run(adapter.synthesize(" ", voice()))
    invalid = voice()
    invalid.validation_status = "invalid"
    rejected = asyncio.run(adapter.synthesize("text", invalid))
    assert empty.ok is True and empty.provider == "noop"
    assert rejected.ok is False
    assert rows(caplog) == []
