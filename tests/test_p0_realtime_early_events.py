"""Real route must release captions before TTS and fail closed on partial streams."""
import asyncio
import base64
import hashlib
import hmac
import json
import time
from types import SimpleNamespace

import pytest
from starlette.responses import StreamingResponse

from services import copyfast_realtime_translate as realtime
from services.realtime_asr_adapter import RealtimeASRResult
from services.realtime_translation_adapter import RealtimeTranslationResult
from services.realtime_tts_adapter import RealtimeTTSResult
from services.realtime_voice_resolution import ResolvedVoice

REAL_AUTH = realtime.verify_internal_realtime_bridge_auth
REAL_TRANSLATE = realtime.RealtimeTranslationAdapter.translate
REAL_TTS = realtime.RealtimeTTSAdapter.synthesize


@pytest.fixture
def adapters(monkeypatch):
    calls = []
    monkeypatch.setattr(realtime, "verify_internal_realtime_bridge_auth",
                        lambda **kwargs: (True, "OK", 200))
    monkeypatch.setattr(
        realtime.RealtimeVoiceResolver, "resolve",
        lambda *args, **kwargs: ResolvedVoice(
            voice_id="vi-VN-NamMinhNeural", provider="test", gender="male",
            language_code="vi",
        ),
    )

    async def transcribe(self, segment, language):
        calls.append("asr")
        return RealtimeASRResult(True, "A black hole.", 0, 4000, language="en")

    async def translate(self, text, target_language):
        calls.append("translation")
        return RealtimeTranslationResult(True, text, "Một hố đen.", "vi")

    async def synthesize(self, text, voice):
        calls.append("tts")
        return RealtimeTTSResult(True, "YXVkaW8=", 1000)

    monkeypatch.setattr(realtime.RealtimeASRAdapter, "transcribe", transcribe)
    monkeypatch.setattr(realtime.RealtimeTranslationAdapter, "translate", translate)
    monkeypatch.setattr(realtime.RealtimeTTSAdapter, "synthesize", synthesize)
    return calls


def chunk_request(**overrides):
    data = dict(session_id="private-session", actor_id="private-owner", sequence=20,
                segment_id="private-segment", start_ms=0, end_ms=4000,
                pcm_bytes_b64=base64.b64encode(b"\x01\x00" * 320).decode(),
                source_language="en", target_language="vi",
                mode="LIVE_DUB_BILINGUAL", stream_events=True)
    data.update(overrides)
    return realtime.ProcessChunkRequest(**data)


async def open_stream(req):
    try:
        response = await asyncio.wait_for(
            realtime.internal_process_realtime_chunk(req, SimpleNamespace(headers={})), 0.5)
    except asyncio.TimeoutError:
        pytest.fail("opt-in route waited for blocked TTS instead of opening the stream")
    assert isinstance(response, StreamingResponse), "opt-in route must stream before TTS completes"
    assert response.media_type == "application/x-ndjson"
    return response.body_iterator


def test_source_and_translation_arrive_while_tts_is_blocked(monkeypatch, adapters):
    async def run():
        entered, release = asyncio.Event(), asyncio.Event()

        async def blocked_tts(self, text, voice):
            entered.set()
            await release.wait()
            return RealtimeTTSResult(True, "YXVkaW8=", 1000)

        monkeypatch.setattr(realtime.RealtimeTTSAdapter, "synthesize", blocked_tts)
        stream = await open_stream(chunk_request())
        assert json.loads(await anext(stream))["source_text"] == "A black hole."
        assert json.loads(await anext(stream))["translated_text"] == "Một hố đen."
        audio_task = asyncio.create_task(anext(stream))
        try:
            await asyncio.wait_for(entered.wait(), 0.5)
            assert not audio_task.done(), "TTS must still be blocked after captions are available"
            release.set()
            assert json.loads(await audio_task)["audio_b64"] == "YXVkaW8="
            final = json.loads(await anext(stream))
            assert final == {
                "type": "chunk.complete", "ok": True, "session_id": "private-session",
                "segment_id": "private-segment", "sequence": 20,
            }
            with pytest.raises(StopAsyncIteration):
                await anext(stream)
        finally:
            release.set()
            await asyncio.gather(audio_task, return_exceptions=True)
            await stream.aclose()
    asyncio.run(run())


@pytest.mark.parametrize("mode,types", [
    ("CAPTION_ONLY", ["stt.final", "chunk.complete"]),
    ("CAPTION_TRANSLATE", ["stt.final", "translation.final", "chunk.complete"]),
    ("LIVE_DUB", ["stt.final", "translation.final", "tts.audio", "chunk.complete"]),
    ("LIVE_DUB_BILINGUAL", ["stt.final", "translation.final", "tts.audio", "chunk.complete"]),
])
def test_modes_have_ordered_events_and_one_completion(adapters, mode, types):
    async def run():
        stream = await open_stream(chunk_request(mode=mode))
        records = [json.loads(line) async for line in stream]
        assert [record["type"] for record in records] == types
        assert all(record["segment_id"] == "private-segment" for record in records)
    asyncio.run(run())


def test_closing_after_translation_never_starts_tts(adapters):
    async def run():
        stream = await open_stream(chunk_request())
        assert json.loads(await anext(stream))["type"] == "stt.final"
        assert json.loads(await anext(stream))["type"] == "translation.final"
        await stream.aclose()
        assert adapters == ["asr", "translation"]
    asyncio.run(run())


def test_explicit_successful_no_speech_finishes_without_translation_or_tts_provider(
    monkeypatch, adapters,
):
    async def no_speech(self, segment, language):
        return RealtimeASRResult(True, "", 0, 4000, language="en", provider="vad_silence")

    monkeypatch.setattr(realtime.RealtimeASRAdapter, "transcribe", no_speech)
    monkeypatch.setattr(realtime.RealtimeTranslationAdapter, "translate", REAL_TRANSLATE)
    monkeypatch.setattr(realtime.RealtimeTTSAdapter, "synthesize", REAL_TTS)

    def forbidden_provider():
        raise AssertionError("empty successful speech must not resolve another provider")

    monkeypatch.setattr("services.realtime_translation_adapter.get_canonical_translation_primitive",
                        forbidden_provider)
    monkeypatch.setattr("services.realtime_tts_adapter.get_canonical_tts_primitive", forbidden_provider)

    async def run():
        stream = await open_stream(chunk_request())
        records = [json.loads(line) async for line in stream]
        assert [record["type"] for record in records] == [
            "stt.final", "translation.final", "tts.audio", "chunk.complete",
        ]
        assert records[0]["source_text"] == ""
        assert records[1]["translated_text"] == ""
        assert records[2]["audio_b64"] == ""
        assert records[-1]["ok"] is True
        assert adapters == []
    asyncio.run(run())


@pytest.mark.parametrize("stage", ["asr", "asr_no_detail", "translation", "tts", "tts_exception"])
def test_partial_failure_has_safe_error_and_no_completion(monkeypatch, adapters, stage):
    async def fail_asr(self, segment, language):
        return RealtimeASRResult(
            False, "", 0, 4000,
            error=None if stage == "asr_no_detail" else "private-upstream-secret")

    async def fail_translation(self, text, target_language):
        return RealtimeTranslationResult(False, text, "", "vi", error="private-upstream-secret")

    async def fail_tts(self, text, voice):
        if stage == "tts_exception":
            raise RuntimeError("private-upstream-secret")
        return RealtimeTTSResult(False, None, 0, error="private-upstream-secret")

    if stage.startswith("asr"):
        monkeypatch.setattr(realtime.RealtimeASRAdapter, "transcribe", fail_asr)
    elif stage == "translation":
        monkeypatch.setattr(realtime.RealtimeTranslationAdapter, "translate", fail_translation)
    else:
        monkeypatch.setattr(realtime.RealtimeTTSAdapter, "synthesize", fail_tts)

    async def run():
        stream = await open_stream(chunk_request())
        lines = [line async for line in stream]
        records = [json.loads(line) for line in lines]
        assert records[-1]["type"] == "chunk.error"
        assert records[-1]["ok"] is False
        assert not any(record["type"] in ("chunk.complete", "tts.audio") for record in records)
        assert "private-upstream-secret" not in "".join(lines)
        if stage.startswith("asr") or stage == "translation":
            assert "tts" not in adapters
    asyncio.run(run())


def test_stream_flag_cannot_bypass_auth_or_run_providers(monkeypatch, adapters):
    monkeypatch.setattr(realtime, "verify_internal_realtime_bridge_auth",
                        lambda **kwargs: (False, "SIGNATURE_INVALID", 401))
    with pytest.raises(realtime.HTTPException) as error:
        asyncio.run(realtime.internal_process_realtime_chunk(
            chunk_request(), SimpleNamespace(headers={})))
    assert error.value.status_code == 401
    assert adapters == []


def test_legacy_json_contract_remains_default(adapters):
    req = chunk_request(stream_events=False)
    result = asyncio.run(realtime.internal_process_realtime_chunk(req, SimpleNamespace(headers={})))
    assert result["ok"] is True
    assert [event["type"] for event in result["events"]] == [
        "stt.final", "translation.final", "tts.audio",
    ]
    assert result["events"][1]["translated_text"] == "Một hố đen."
    assert adapters == ["asr", "translation", "tts"]


def test_real_signed_body_rejects_tampered_stream_flag(monkeypatch, adapters):
    import httpx
    from fastapi import FastAPI

    monkeypatch.setattr(realtime, "verify_internal_realtime_bridge_auth", REAL_AUTH)
    monkeypatch.setenv("CORE_BRIDGE_TOKEN", "test-only-token")
    monkeypatch.setenv("CORE_BRIDGE_HMAC_SECRET", "test-only-secret")
    app = FastAPI()
    app.include_router(realtime.internal_router)
    req = chunk_request()
    payload = req.model_dump() if hasattr(req, "model_dump") else req.dict()
    payload["stream_events"] = False
    original_body = json.dumps(payload, separators=(",", ":")).encode()
    stamp = str(int(time.time()))
    path = "/internal/v1/realtime/process-chunk"
    digest = hashlib.sha256(original_body).hexdigest()
    message = f"{stamp}.test-nonce.POST.{path}.{digest}.private-owner".encode()
    signature = hmac.new(b"test-only-secret", message, hashlib.sha256).hexdigest()
    headers = {
        "Authorization": "Bearer test-only-token", "Content-Type": "application/json",
        "X-TOAN-AAS-Signature": signature, "X-TOAN-AAS-Timestamp": stamp,
        "X-TOAN-AAS-Request-ID": "test-nonce", "X-TOAN-AAS-Actor-ID": "private-owner",
    }

    async def run():
        async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app),
                                     base_url="http://test") as client:
            payload["stream_events"] = True
            body = json.dumps(payload, separators=(",", ":")).encode()
            denied = await client.post(path, content=body, headers=headers)
            assert denied.status_code == 401
            assert adapters == []
            digest = hashlib.sha256(body).hexdigest()
            message = f"{stamp}.test-nonce.POST.{path}.{digest}.private-owner".encode()
            headers["X-TOAN-AAS-Signature"] = hmac.new(
                b"test-only-secret", message, hashlib.sha256).hexdigest()
            response = await client.post(path, content=body, headers=headers)
            assert response.status_code == 200
            assert response.headers["content-type"] == "application/x-ndjson"
            assert response.headers["cache-control"] == "no-store"
            assert [json.loads(line)["type"] for line in response.text.splitlines()] == [
                "stt.final", "translation.final", "tts.audio", "chunk.complete",
            ]
    asyncio.run(run())


@pytest.mark.parametrize("denial", ["actor", "voice", "mode"])
def test_preflight_denial_opens_no_stream_and_runs_no_provider(monkeypatch, adapters, denial):
    req = chunk_request()
    headers = {}
    if denial == "actor":
        headers = {"x-toan-aas-actor-id": "other-owner"}
    elif denial == "mode":
        req.mode = "INVALID"
    else:
        req.voice_profile_id = "foreign-profile"
        monkeypatch.setattr(
            realtime.RealtimeVoiceResolver, "resolve",
            lambda *args, **kwargs: ResolvedVoice(
                voice_id="", provider="test", gender="male", language_code="vi",
                validation_status="invalid", error_code="FOREIGN_PROFILE_BLOCKED"),
        )
    with pytest.raises(realtime.HTTPException) as error:
        asyncio.run(realtime.internal_process_realtime_chunk(req, SimpleNamespace(headers=headers)))
    assert error.value.status_code == (403 if denial == "voice" else 400)
    assert adapters == []


def test_asgi_emits_captions_before_tts_and_cancels_inflight_work(monkeypatch, adapters):
    async def run():
        entered, cancelled = asyncio.Event(), asyncio.Event()
        sent = []

        async def blocked_tts(self, text, voice):
            entered.set()
            try:
                await asyncio.Event().wait()
            finally:
                cancelled.set()

        async def receive():
            await asyncio.Event().wait()

        async def send(message):
            sent.append(message)

        monkeypatch.setattr(realtime.RealtimeTTSAdapter, "synthesize", blocked_tts)
        try:
            response = await asyncio.wait_for(realtime.internal_process_realtime_chunk(
                chunk_request(), SimpleNamespace(headers={})), 0.5)
        except asyncio.TimeoutError:
            pytest.fail("ASGI streaming response must open before blocked TTS")
        assert isinstance(response, StreamingResponse)
        task = asyncio.create_task(response({"type": "http", "asgi": {"spec_version": "2.4"}},
                                            receive, send))
        try:
            await asyncio.wait_for(entered.wait(), 0.5)
            assert sent[0]["type"] == "http.response.start"
            records = [json.loads(item["body"]) for item in sent
                       if item["type"] == "http.response.body" and item.get("body")]
            assert [record["type"] for record in records] == ["stt.final", "translation.final"]
            assert not task.done()
        finally:
            task.cancel()
            await asyncio.gather(task, return_exceptions=True)
        assert cancelled.is_set()
        assert not any(b"chunk.complete" in item.get("body", b"")
                       if isinstance(item.get("body", b""), bytes)
                       else "chunk.complete" in item["body"] for item in sent)
    asyncio.run(run())
