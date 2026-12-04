"""Canonical Bot Core Realtime TTS Adapter (RT-01 / RT-FIX1).

Governed by owner-governed-codex, locked-focus-engineering.
Enforces:
1. Low-latency chunk speech synthesis for live dubbing.
2. Canonical binding to Bot TTS primitive (bot.tts_edge_bytes) WITHOUT requiring request-time context dictionary.
3. Zero-cost testing guard: supports dependency injection / mock hook without external provider network calls.
4. Returns base64 audio payload and duration for audio ducking synchronization.
"""

from __future__ import annotations

import base64
from collections import OrderedDict
import inspect
import logging
import time
from dataclasses import dataclass
from typing import Any, Callable, Dict, Optional

from services.realtime_voice_resolution import ResolvedVoice

logger = logging.getLogger(__name__)


@dataclass
class RealtimeTTSResult:
    ok: bool
    audio_base64: Optional[str]
    duration_ms: int
    format: str = "mp3"
    sample_rate: int = 24000
    provider: str = "mock"
    error: Optional[str] = None
    error_code: Optional[str] = None


_TEST_MOCK_TTS_HANDLER: Optional[Callable[[str, ResolvedVoice], RealtimeTTSResult]] = None
_CANONICAL_TTS_PRIMITIVE: Optional[Callable] = None


class ScopedPreferenceCache:
    """Bounded, idle-expiring state; detached old dictionaries stay detached."""

    def __init__(self, max_entries=128, ttl_seconds=120, clock=None):
        self._max_entries = max_entries
        self._ttl_seconds = ttl_seconds
        self._clock = clock or time.monotonic
        self._entries = OrderedDict()

    def get(self, key):
        now = self._clock()
        expired = [
            key for key, (last_access, _) in self._entries.items()
            if now - last_access >= self._ttl_seconds or now < last_access
        ]
        for expired_key in expired:
            del self._entries[expired_key]
        entry = self._entries.pop(key, None)
        preferences = {} if entry is None else entry[1]
        self._entries[key] = (now, preferences)
        while len(self._entries) > self._max_entries:
            self._entries.popitem(last=False)
        return preferences


_BACKEND_PREFERENCES = ScopedPreferenceCache()


def set_test_tts_mock_handler(
    handler: Optional[Callable[[str, ResolvedVoice], RealtimeTTSResult]]
) -> None:
    """Sets a mock handler for testing environment."""
    global _TEST_MOCK_TTS_HANDLER
    _TEST_MOCK_TTS_HANDLER = handler


def set_canonical_tts_primitive(primitive: Optional[Callable]) -> None:
    """Dependency injection hook for binding the canonical TTS primitive."""
    global _CANONICAL_TTS_PRIMITIVE
    _CANONICAL_TTS_PRIMITIVE = primitive


def get_canonical_tts_primitive() -> Optional[Callable]:
    """Resolves and returns the canonical TTS primitive without blocking on cold module imports."""
    global _CANONICAL_TTS_PRIMITIVE
    if _CANONICAL_TTS_PRIMITIVE is not None:
        return _CANONICAL_TTS_PRIMITIVE
    import sys
    for mod_name in ("bot", "__main__"):
        bot_mod = sys.modules.get(mod_name)
        if bot_mod is not None and callable(getattr(bot_mod, "realtime_dub_tts_bytes", None)):
            _CANONICAL_TTS_PRIMITIVE = bot_mod.realtime_dub_tts_bytes
            return _CANONICAL_TTS_PRIMITIVE
        if bot_mod is not None and hasattr(bot_mod, "tts_edge_bytes"):
            _CANONICAL_TTS_PRIMITIVE = bot_mod.tts_edge_bytes
            return _CANONICAL_TTS_PRIMITIVE
    return None


class RealtimeTTSAdapter:
    """Adapter for synthesizing translated sentences into audio chunks for dubbing."""

    def __init__(self, default_format: str = "mp3", tts_primitive: Optional[Callable] = None,
                 *, session_scope=None):
        self.default_format = default_format
        self._primitive = tts_primitive
        self._session_scope = session_scope

    async def synthesize(
        self,
        text: str,
        voice: ResolvedVoice,
        context: Optional[Dict[str, Any]] = None,
    ) -> RealtimeTTSResult:
        """Synthesizes text into base64 audio with specified voice."""
        clean_text = text.strip()
        if not clean_text:
            return RealtimeTTSResult(
                ok=True,
                audio_base64=None,
                duration_ms=0,
                format=self.default_format,
                provider="noop",
            )

        if voice.validation_status != "valid" or not voice.voice_id:
            return RealtimeTTSResult(
                ok=False,
                audio_base64=None,
                duration_ms=0,
                format=self.default_format,
                provider=voice.provider or "unknown",
                error_code=voice.error_code or "INVALID_VOICE",
            )

        # Check if test mock handler is active
        if _TEST_MOCK_TTS_HANDLER is not None:
            return _TEST_MOCK_TTS_HANDLER(clean_text, voice)

        # Resolve canonical TTS primitive
        tts_func = self._primitive
        if tts_func is None and context and "bot_tts_func" in context:
            tts_func = context["bot_tts_func"]
        if tts_func is None:
            tts_func = get_canonical_tts_primitive()

        if tts_func is not None:
            try:
                # Invoke bound canonical TTS primitive (either realtime_dub_tts_bytes or legacy tts_edge_bytes / test mock)
                kwargs = {"voice_id": voice.voice_id}
                try:
                    sig_params = inspect.signature(tts_func).parameters
                    has_var_kw = any(p.kind is inspect.Parameter.VAR_KEYWORD for p in sig_params.values())
                    if has_var_kw or "gender" in sig_params:
                        kwargs["gender"] = voice.gender
                    if has_var_kw or "language_code" in sig_params:
                        kwargs["language_code"] = voice.language_code
                    if has_var_kw or "voice_vault_id" in sig_params:
                        kwargs["voice_vault_id"] = voice.voice_vault_id or ""
                    if has_var_kw or "speed" in sig_params:
                        kwargs["speed"] = voice.speed
                    preference_param = sig_params.get("backend_preference")
                    scope = self._session_scope
                    if (preference_param is not None and preference_param.kind in (
                            inspect.Parameter.POSITIONAL_OR_KEYWORD, inspect.Parameter.KEYWORD_ONLY)
                            and not str(voice.voice_vault_id or "").strip()
                            and type(scope) is tuple and len(scope) == 2
                            and all(type(part) is str and 0 < len(part) <= 128 for part in scope)):
                        key = (*scope, voice.voice_id, voice.provider, voice.language_code,
                               voice.gender, voice.speed)
                        try:
                            kwargs["backend_preference"] = _BACKEND_PREFERENCES.get(key)
                        except Exception:
                            pass  # Optional affinity must not prevent canonical synthesis.
                except (TypeError, ValueError):
                    pass
                res = await tts_func(clean_text, **kwargs)
                audio_bytes = b""
                dur_ms = 1500
                detail_msg = None
                if isinstance(res, tuple):
                    status, audio_bytes, detail, _ = res
                    ok = (status == "PASS" and bool(audio_bytes))
                    if not ok:
                        detail_msg = str(detail or status or "tts_failed")
                elif isinstance(res, dict):
                    audio_bytes = res.get("audio_bytes") or b""
                    ok = bool(res.get("ok", bool(audio_bytes)))
                    dur_ms = int(res.get("duration_seconds", 1.5) * 1000)
                    if not ok:
                        detail_msg = str(res.get("error") or res.get("error_code") or "tts_failed")
                else:
                    ok = False
                    detail_msg = "invalid_tts_response"

                b64_str = base64.b64encode(audio_bytes).decode("ascii") if audio_bytes else None
                backend = "unknown"
                if isinstance(res, tuple) and status == "PASS" and type(detail) is str:
                    candidate = detail[:64].partition(":")[0]
                    if candidate in ("shopaikey_minimax", "key4u_minimax", "direct_minimax",
                                     "edge_tts", "gtts_fallback"):
                        backend = candidate
                try:
                    logger.info("realtime_tts_backend backend=%s audio=%d", backend, int(bool(b64_str)))
                except Exception:
                    pass  # Observability must not change the canonical synthesis result.
                return RealtimeTTSResult(
                    ok=bool(b64_str),
                    audio_base64=b64_str,
                    duration_ms=dur_ms,
                    format=self.default_format,
                    provider=voice.provider,
                    error=detail_msg,
                )
            except Exception as e:
                logger.warning(f"Canonical TTS execution error: {e}")
                return RealtimeTTSResult(
                    ok=False,
                    audio_base64=None,
                    duration_ms=0,
                    error=str(e),
                    provider=voice.provider,
                )

        return RealtimeTTSResult(
            ok=False,
            audio_base64=None,
            duration_ms=0,
            error="no_tts_provider_configured",
            provider="none",
        )
