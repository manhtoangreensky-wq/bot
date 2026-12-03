"""Realtime context binding to already-loaded canonical Bot DeepL configuration."""

from collections.abc import Awaitable, Callable, Mapping, Sequence
import asyncio
import sys

from httpx import AsyncClient

from services.realtime_interpreter.context import (
    TranslationRequest, _nonempty_text, make_contextual_translation_primitive,
)
from services.realtime_interpreter.deepl import make_deepl_context_port

_DEFAULT_DEEPL_URL = "https://api-free.deepl.com/v2/translate"


def _resolve_bot_module():
    for name in ("bot", "__main__"):
        module = sys.modules.get(name)
        if (module is not None
                and callable(getattr(module, "subdub_translation_provider_name", None))
                and callable(getattr(module, "resolve_translate_target", None))):
            return module
    return None


def _record(module, ok, detail, *, called, provider, actor):
    save_result = getattr(module, "save_tool_test_result", None)
    save_attempt = getattr(module, "save_provider_attempt", None)
    status = "PASS" if ok else "FAIL"
    if callable(save_result):
        save_result("translation_text", status, detail, actor)
    if callable(save_attempt):
        save_attempt("translation_text", {
            "called": called, "provider": provider, "route": "subdub_realtime_context",
            "status": status, "error": "" if ok else "realtime_context_translation_failed",
        }, actor)


def make_realtime_context_primitive(
    history: Sequence[tuple[str, str]], *, source_language: str,
    target_language: str, actor_id: str,
) -> Callable[..., Awaitable[dict[str, str]]]:
    """Freeze the signed request history; own no cross-request session state."""
    clean_source = _nonempty_text(source_language, "source_language")
    clean_target = _nonempty_text(target_language, "target_language")
    actor = str(actor_id or "").strip()
    if not isinstance(history, Sequence) or isinstance(history, (str, bytes)):
        raise ValueError("history must be a sequence of text pairs")
    turns = []
    for turn in history:
        if not isinstance(turn, (tuple, list)) or len(turn) != 2:
            raise ValueError("context turn must contain source and translation")
        turns.append((_nonempty_text(turn[0], "context source"),
                      _nonempty_text(turn[1], "context translation")))
    frozen_history = tuple(turns)

    async def port(request: TranslationRequest) -> dict[str, str]:
        module = _resolve_bot_module()
        if module is None:
            raise RuntimeError("realtime_context_not_configured")
        provider, attempted = "", False
        try:
            provider = str(module.subdub_translation_provider_name() or "").strip().lower()
            if provider != "deepl":
                raise RuntimeError("realtime_context_provider_unsupported")
            key = str(getattr(module, "DEEPL_API_KEY", "") or "").strip()
            if not key:
                raise RuntimeError("realtime_context_not_configured")
            target = _nonempty_text(module.resolve_translate_target(request.target_language), "target")
            options = getattr(module, "TRANSLATE_LANGUAGE_OPTIONS", None)
            entry = options.get(target) if isinstance(options, Mapping) else None
            code = _nonempty_text(entry.get("deepl") if isinstance(entry, Mapping) else None,
                                  "target_code")
            endpoint = str(getattr(module, "DEEPL_API_URL", "") or "").strip() or _DEFAULT_DEEPL_URL
            async with AsyncClient(
                    timeout=30.0, headers={"Authorization": f"DeepL-Auth-Key {key}"}) as client:
                translate = make_deepl_context_port(
                    client, endpoint=endpoint, target_language=clean_target, target_code=code)
                attempted = True
                result = await translate(request)
        except asyncio.CancelledError:
            raise
        except Exception as exc:
            error = str(exc) if str(exc) in (
                "realtime_context_not_configured", "realtime_context_provider_unsupported"
            ) else "realtime_context_translation_failed"
            _record(module, False, error, called=attempted,
                    provider="deepl" if attempted else (provider or "none"), actor=actor)
            raise RuntimeError(error) from None
        _record(module, True, f"provider=deepl; target={target}; chars={len(result['text'])}",
                called=True, provider="deepl", actor=actor)
        return result

    return make_contextual_translation_primitive(
        port, context_history=lambda: frozen_history,
        source_language=clean_source, target_language=clean_target)
