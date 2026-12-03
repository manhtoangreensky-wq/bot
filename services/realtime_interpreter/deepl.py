"""Unlinked pilot: DeepL context payload using a caller-owned HTTPX client."""

from collections.abc import Awaitable, Callable, Sequence

import httpx

from .context import TranslationRequest, _nonempty_text


def make_deepl_context_port(
    client: httpx.AsyncClient,
    *,
    endpoint: str,
    target_language: str,
    target_code: str,
) -> Callable[[TranslationRequest], Awaitable[dict[str, str]]]:
    """No provider selection, credential lookup, client lifecycle or retries."""
    if not isinstance(client, httpx.AsyncClient):
        raise ValueError("client must be an httpx.AsyncClient")
    endpoint = _nonempty_text(endpoint, "endpoint")
    target_language = _nonempty_text(target_language, "target_language")
    target_code = _nonempty_text(target_code, "target_code")

    async def port(request: TranslationRequest) -> dict[str, str]:
        if not isinstance(request, TranslationRequest):
            raise ValueError("request must be a TranslationRequest")
        _nonempty_text(request.source_text, "source_text")
        if request.target_language != target_language:
            raise ValueError("target language differs from DeepL port configuration")
        if not isinstance(request.history, Sequence) or isinstance(request.history, (str, bytes)):
            raise ValueError("history must be a sequence of text pairs")
        prior_sources = []
        for turn in request.history:
            if not isinstance(turn, (tuple, list)) or len(turn) != 2:
                raise ValueError("history turn must contain source and translation")
            _nonempty_text(turn[0], "context source")
            prior_sources.append(turn[0])
        payload = {"text": [request.source_text], "target_lang": target_code}
        if prior_sources:
            payload["context"] = "\n".join(prior_sources)
        try:
            response = await client.post(endpoint, json=payload, follow_redirects=False)
        except httpx.HTTPError:
            raise RuntimeError("deepl transport request failed") from None
        if response.status_code != 200:
            raise RuntimeError("deepl returned an unsuccessful HTTP response")
        try:
            data = response.json()
        except ValueError:
            raise RuntimeError("deepl returned malformed JSON") from None
        if not isinstance(data, dict):
            raise ValueError("deepl response must be an object")
        translations = data.get("translations")
        if not isinstance(translations, list) or len(translations) != 1:
            raise ValueError("deepl response must contain exactly one translation")
        if not isinstance(translations[0], dict):
            raise ValueError("deepl translation must be an object")
        return {"text": _nonempty_text(translations[0].get("text"), "translation"),
                "provider": "deepl"}

    return port
