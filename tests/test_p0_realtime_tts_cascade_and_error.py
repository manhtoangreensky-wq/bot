"""Unit tests for Realtime TTS provider forwarding and error propagation."""

from __future__ import annotations

import asyncio
import base64
import sys
from types import ModuleType

from services.realtime_tts_adapter import (
    RealtimeTTSAdapter,
    get_canonical_tts_primitive,
    set_canonical_tts_primitive,
)
from services.realtime_voice_resolution import ResolvedVoice


def test_realtime_tts_adapter_forwards_voice_metadata_and_propagates_error(monkeypatch):
    calls = []

    async def rich_primitive(text, *, voice_id="", gender="male", language_code="vi", voice_vault_id="", speed=1.0):
        calls.append((text, voice_id, gender, language_code, voice_vault_id, speed))
        if text == "fail":
            return ("FAIL", b"", "upstream_403", 403)
        return ("PASS", b"MP3AUDIOBYTES", "shopaikey_minimax", 200)

    fake_bot = ModuleType("bot")
    fake_bot.realtime_dub_tts_bytes = rich_primitive
    monkeypatch.setitem(sys.modules, "bot", fake_bot)
    set_canonical_tts_primitive(None)

    async def _run():
        assert get_canonical_tts_primitive() is rich_primitive
        voice = ResolvedVoice(
            voice_id="vault-voice-123",
            provider="voice_vault",
            gender="female",
            language_code="vi",
            voice_vault_id="vp_01",
            speed=1.1,
        )
        adapter = RealtimeTTSAdapter()
        ok_res = await adapter.synthesize("Xin chào", voice=voice)
        assert ok_res.ok is True
        assert base64.b64decode(ok_res.audio_base64 or "") == b"MP3AUDIOBYTES"
        assert calls[0] == ("Xin chào", "vault-voice-123", "female", "vi", "vp_01", 1.1)

        bad_res = await adapter.synthesize("fail", voice=voice)
        assert bad_res.ok is False
        assert bad_res.audio_base64 is None
        assert bad_res.error == "upstream_403"

    try:
        asyncio.run(_run())
    finally:
        set_canonical_tts_primitive(None)


def test_realtime_dub_tts_bytes_timeout_fallback_and_brisk_speed(monkeypatch):
    import bot

    recorded_speeds = []

    async def slow_shopaikey(text, **kwargs):
        recorded_speeds.append(("shopaikey", kwargs.get("voice_speed")))
        await asyncio.sleep(0.25)
        return ("PASS", b"LATE_AUDIO", "too_late", 200)

    async def fail_fast(*args, **kwargs):
        return ("FAIL", b"", "unavailable", 503)

    async def fast_gtts(text, language_code="vi"):
        return ("PASS", b"GTTS_MP3", "gtts", 200)

    async def fast_vault(text, **kwargs):
        recorded_speeds.append(("vault", kwargs.get("voice_speed")))
        return ("PASS", b"VAULT_MP3", "ok", 200)

    monkeypatch.setattr(bot, "REALTIME_DUB_PRIMARY_TIMEOUT_SECONDS", 0.03)
    monkeypatch.setattr(bot, "REALTIME_DUB_SECONDARY_TIMEOUT_SECONDS", 0.03)
    monkeypatch.setattr(bot, "call_shopaikey_minimax_tts_bytes_with_speed", slow_shopaikey)
    monkeypatch.setattr(bot, "call_key4u_minimax_tts_bytes_with_speed", fail_fast)
    monkeypatch.setattr(bot, "call_direct_minimax_tts_bytes_with_speed", fail_fast)
    monkeypatch.setattr(bot, "tts_edge_bytes", fail_fast)
    monkeypatch.setattr(bot, "_google_translate_tts_fallback_bytes", fast_gtts)

    st, audio, detail, code = asyncio.run(
        bot.realtime_dub_tts_bytes("Xin chào", gender="male", language_code="vi", speed=1.0)
    )
    assert st == "PASS"
    assert audio == b"GTTS_MP3"
    assert detail.startswith("gtts_fallback:")
    assert code == 200
    assert recorded_speeds[0] == ("shopaikey", "1.2")

    monkeypatch.setattr(bot, "call_shopaikey_minimax_tts_bytes_with_speed", fast_vault)
    st_v, audio_v, _, _ = asyncio.run(
        bot.realtime_dub_tts_bytes("Xin chào", voice_vault_id="vp_01", voice_id="v_1", speed=1.0)
    )
    assert st_v == "PASS"
    assert audio_v == b"VAULT_MP3"
    assert recorded_speeds[-1] == ("vault", "1")

