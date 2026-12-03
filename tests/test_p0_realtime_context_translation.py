"""Signed realtime context consumer; only provider I/O is replaced locally."""

import asyncio
import hashlib
import hmac
import importlib
import importlib.util
import json
import sys
import time
from types import ModuleType, SimpleNamespace

import httpx
import pytest

from services import copyfast_realtime_translate as rt
import services.realtime_translation_adapter as translation
import services.realtime_tts_adapter as tts
from services.realtime_asr_adapter import RealtimeASRResult
from test_p0_realtime_early_events import (
    REAL_AUTH, REAL_TRANSLATE, REAL_TTS, adapters, chunk_request, open_stream,
)


def require_context():
    assert "translation_context" in rt.ProcessChunkRequest.model_fields, (
        "signed realtime context request field is missing")
    assert importlib.util.find_spec("services.realtime_context_translation") is not None, (
        "canonical realtime context binding is missing")
    return importlib.import_module("services.realtime_context_translation")


@pytest.fixture
def context_api(monkeypatch, adapters):
    def configure():
        binding = require_context()
        requests, reports, client_options = [], [], []
        api = ModuleType("bot")
        api.DEEPL_API_KEY = "diagnostic-placeholder-only"
        api.DEEPL_API_URL = "https://deepl.invalid/v2/translate"
        api.TRANSLATE_LANGUAGE_OPTIONS = {"vi": {"deepl": "VI"}}
        api.resolve_translate_target = lambda value: "vi"
        api.subdub_translation_provider_name = lambda: "deepl"
        api.save_tool_test_result = lambda *args: reports.append(("tool", args))
        api.save_provider_attempt = lambda *args: reports.append(("provider", args))
        api.translate_subtitle_text = lambda *args, **kwargs: pytest.fail(
            "context must not silently use the noncontext legacy primitive")
        monkeypatch.setitem(sys.modules, "bot", api)
        monkeypatch.setattr(translation, "_TEST_MOCK_TRANSLATION_HANDLER", None)
        monkeypatch.setattr(rt.RealtimeTranslationAdapter, "translate", REAL_TRANSLATE)
        response = {"status": 200}
        real_client = httpx.AsyncClient

        def handler(request):
            requests.append(request)
            return (httpx.Response(503, text="PRIVATE_DIAGNOSTIC_HTTP_BODY")
                    if response["status"] != 200 else httpx.Response(
                        200, json={"translations": [{"text": "Only current target."}]}))

        def client_factory(**kwargs):
            client_options.append(kwargs)
            return real_client(transport=httpx.MockTransport(handler), **kwargs)

        monkeypatch.setattr(binding, "AsyncClient", client_factory)
        return SimpleNamespace(api=api, requests=requests, reports=reports,
                               client_options=client_options, response=response, calls=adapters)

    return configure


def turn(source="Previous source.", target="Previous target."):
    return {"source_text": source, "translated_text": target}


async def records(req):
    stream = await open_stream(req)
    return [json.loads(line) async for line in stream]


def test_context_request_is_typed_bounded_and_none_remains_legacy():
    require_context()
    assert chunk_request().translation_context is None
    assert chunk_request(translation_context=[]).translation_context == []
    valid = chunk_request(translation_context=[turn()])
    assert valid.translation_context[0].source_text == "Previous source."
    for history in ([turn()] * 4, [turn(source="x" * 4001)],
                    [turn(target="x" * 4001)], [turn(source=12)], [turn(target="")]):
        with pytest.raises(ValueError):
            chunk_request(translation_context=history)


@pytest.mark.parametrize("overrides", [
    {"stream_events": False}, {"mode": "CAPTION_ONLY"},
    {"translation_context": [turn(source=" ")]},
    {"translation_context": [turn(target="\t")]},
])
def test_invalid_context_combination_rejects_before_asr_or_provider(context_api, overrides):
    context_api = context_api()
    options = {"translation_context": [turn()]}
    options.update(overrides)
    req = chunk_request(**options)
    with pytest.raises(rt.HTTPException) as error:
        asyncio.run(rt.internal_process_realtime_chunk(req, SimpleNamespace(headers={})))
    assert error.value.status_code in (400, 422)
    assert context_api.calls == []
    assert context_api.requests == []


@pytest.mark.parametrize("history", [[], [turn("One.", "Một."), turn("Two.", "Hai.")]])
def test_actual_adapter_uses_canonical_deepl_context_and_reports_version(context_api, history):
    context_api = context_api()
    req = chunk_request(translation_context=history)
    events = asyncio.run(records(req))
    assert [event["type"] for event in events] == [
        "stt.final", "translation.final", "tts.audio", "chunk.complete"]
    assert events[1]["translation_context_version"] == 1
    assert events[1]["translated_text"] == "Only current target."
    assert len(context_api.requests) == 1
    request = context_api.requests[0]
    expected = {"text": ["A black hole."], "target_lang": "VI"}
    if history:
        expected["context"] = "One.\nTwo."
    assert json.loads(request.content) == expected
    assert str(request.url) == context_api.api.DEEPL_API_URL
    assert request.headers["authorization"] == "DeepL-Auth-Key diagnostic-placeholder-only"
    assert context_api.client_options[0]["timeout"] == 30.0
    attempts = [args for category, args in context_api.reports if category == "provider"]
    assert attempts and attempts[-1][1]["called"] is True
    assert attempts[-1][1]["provider"] == "deepl"
    assert attempts[-1][1]["status"] == "PASS"
    assert attempts[-1][-1] == req.actor_id


@pytest.mark.parametrize("failure", ["http", "policy"])
def test_context_failure_has_no_fallback_or_success_completion(context_api, failure):
    context_api = context_api()
    if failure == "http":
        context_api.response["status"] = 503
    else:
        context_api.api.subdub_translation_provider_name = lambda: "key4u"
    events = asyncio.run(records(chunk_request(translation_context=[turn()])))
    assert events[-1]["type"] == "chunk.error"
    assert not any(event["type"] in ("translation.final", "chunk.complete", "tts.audio")
                   for event in events)
    assert len(context_api.requests) == (1 if failure == "http" else 0)
    assert "PRIVATE_DIAGNOSTIC_HTTP_BODY" not in json.dumps(events)


def test_context_empty_asr_remains_noop_without_provider_resolution(context_api, monkeypatch):
    context_api = context_api()
    async def empty(self, segment, language):
        return RealtimeASRResult(True, "", 0, 4000, language="en", provider="vad_silence")

    def forbidden(*args, **kwargs):
        pytest.fail("no-speech must not resolve a translation/TTS provider")

    monkeypatch.setattr(rt.RealtimeASRAdapter, "transcribe", empty)
    monkeypatch.setattr(rt.RealtimeTTSAdapter, "synthesize", REAL_TTS)
    monkeypatch.setattr(translation, "get_canonical_translation_primitive", forbidden)
    monkeypatch.setattr(tts, "get_canonical_tts_primitive", forbidden)
    context_api.api.subdub_translation_provider_name = forbidden
    events = asyncio.run(records(chunk_request(translation_context=[turn()])))
    assert events[1]["translated_text"] == ""
    assert events[1]["translation_context_version"] == 1
    assert events[2]["audio_b64"] == ""
    assert events[-1]["type"] == "chunk.complete"
    assert context_api.requests == []
    assert context_api.reports == []


def raw_payload(req, history):
    return {
        "session_id": req.session_id, "actor_id": req.actor_id, "sequence": req.sequence,
        "segment_id": req.segment_id, "pcm_bytes_b64": req.pcm_bytes_b64,
        "start_ms": req.start_ms, "end_ms": req.end_ms,
        "source_language": req.source_language, "target_language": req.target_language,
        "mode": req.mode, "voice_profile_id": req.voice_profile_id,
        "gender_preference": req.gender_preference, "stream_events": True,
        "translation_context": history}


def authenticated_headers(body, actor):
    stamp = str(int(time.time()))
    request_id = "diagnostic-context-request"
    digest = hashlib.sha256(body).hexdigest()
    signed = (f"{stamp}.{request_id}.POST./internal/v1/realtime/process-chunk."
              f"{digest}.{actor}").encode()
    return {"authorization": "Bearer diagnostic-token", "x-toan-aas-timestamp": stamp,
            "x-toan-aas-request-id": request_id, "x-toan-aas-actor-id": actor,
            "x-toan-aas-signature": hmac.new(
                b"diagnostic-hmac", signed, hashlib.sha256).hexdigest()}


@pytest.mark.parametrize("tampered", [False, True])
def test_real_hmac_covers_context_in_raw_and_reconstructed_body(
        context_api, monkeypatch, tampered):
    context_api = context_api()
    monkeypatch.setattr(rt, "verify_internal_realtime_bridge_auth", lambda **kwargs: REAL_AUTH(
        **kwargs, token_override="diagnostic-token", secret_override="diagnostic-hmac"))
    req = chunk_request(translation_context=[turn()])
    original = json.dumps(raw_payload(req, [turn()]), separators=(",", ":"),
                          ensure_ascii=False).encode()
    headers = authenticated_headers(original, req.actor_id)
    request = SimpleNamespace(headers=headers)
    if tampered:
        changed = json.dumps(raw_payload(req, [turn(source="Tampered.")]),
                             separators=(",", ":"), ensure_ascii=False).encode()

        async def body():
            return changed

        request.body = body
        with pytest.raises(rt.HTTPException) as error:
            asyncio.run(rt.internal_process_realtime_chunk(req, request))
        assert error.value.status_code == 401
        assert context_api.calls == []
        assert context_api.requests == []
    else:
        async def run():
            response = await rt.internal_process_realtime_chunk(req, request)
            return [json.loads(line) async for line in response.body_iterator]

        events = asyncio.run(run())
        assert events[1]["translation_context_version"] == 1
        assert events[-1]["type"] == "chunk.complete"
        assert len(context_api.requests) == 1
