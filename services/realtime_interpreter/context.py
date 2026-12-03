"""Stateless realtime binding: pass caller-owned history to a contextual port.

The caller owns session identity, bounded history, ordering, retries and commit.
This module owns none of those authorities and implements no provider client.
"""

from collections.abc import Awaitable, Callable, Mapping, Sequence
from dataclasses import dataclass


@dataclass(frozen=True)
class TranslationRequest:
    source_text: str
    source_language: str
    target_language: str
    history: tuple[tuple[str, str], ...]


def _nonempty_text(value: object, name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be nonempty text")
    return value.strip()


def make_contextual_translation_primitive(
    translation_port: Callable[[TranslationRequest], Awaitable[Mapping]],
    *,
    context_history: Callable[[], Sequence[tuple[str, str]]],
    source_language: str = "auto",
    target_language: str = "vi",
) -> Callable[..., Awaitable[dict[str, str]]]:
    """Return a callable compatible with RealtimeTranslationAdapter injection.

    Only this separate port receives a TranslationRequest. The legacy shared
    translate_subtitle_text signature is neither invoked nor extended.
    """
    if not callable(translation_port) or not callable(context_history):
        raise ValueError("translation_port and context_history must be callable")
    source_language = _nonempty_text(source_language, "source_language")
    target_language = _nonempty_text(target_language, "target_language")

    async def translate(
        text: str,
        target_lang: str = target_language,
        allow_confirmed_product: bool = False,
    ) -> dict[str, str]:
        # Compatibility argument is not provider authorization for this port.
        source_text = _nonempty_text(text, "source_text")
        if target_lang != target_language:
            raise ValueError("target language differs from the context binding")
        prior_turns = context_history()
        if not isinstance(prior_turns, Sequence) or isinstance(prior_turns, str):
            raise ValueError("context history must be a sequence of text pairs")
        snapshot = []
        for turn in prior_turns:
            if not isinstance(turn, (tuple, list)) or len(turn) != 2:
                raise ValueError("context turn must contain source and translation")
            snapshot.append((_nonempty_text(turn[0], "context source"),
                             _nonempty_text(turn[1], "context translation")))
        request = TranslationRequest(source_text, source_language,
                                     target_language, tuple(snapshot))
        response = await translation_port(request)
        if not isinstance(response, Mapping) or response.get("ok") is False:
            raise ValueError("translation port failed or returned an invalid result")
        return {
            "text": _nonempty_text(response.get("text"), "translation"),
            "provider": _nonempty_text(response.get("provider"), "provider"),
        }

    return translate
