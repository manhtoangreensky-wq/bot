"""Real HTTPX request mechanics with local responses, not translation quality."""

import asyncio
import json
from pathlib import Path
import sys
import unittest

import httpx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from services.realtime_interpreter.context import TranslationRequest, make_contextual_translation_primitive

try:
    from services.realtime_interpreter.deepl import make_deepl_context_port
except ModuleNotFoundError as exc:
    if exc.name != "services.realtime_interpreter.deepl":
        raise
    make_deepl_context_port = None

ENDPOINT = "https://deepl.invalid/v2/translate-diagnostic-path"
AUTH = "DeepL-Auth-Key diagnostic-placeholder-only"
MARKER = "DIAGNOSTIC_RAW_BODY_ONLY"


class DeeplContextPortTests(unittest.TestCase):
    def setUp(self):
        if make_deepl_context_port is None:
            self.fail("DeepL context port not implemented")

    def port(self, client, **kwargs):
        return make_deepl_context_port(
            client, endpoint=ENDPOINT, target_language="vi", target_code="VI", **kwargs
        )

    def test_context_binding_sends_only_current_source_with_separate_prior_sources(self):
        captured = []
        history = [("Prior one.", "Old target one."), ("Prior two.", "Old target two.")]

        def handler(request):
            captured.append(request)
            return httpx.Response(200, json={"translations": [
                {"detected_source_language": "EN", "text": "Current-target"}]})

        async def run():
            async with httpx.AsyncClient(transport=httpx.MockTransport(handler),
                                         headers={"Authorization": AUTH}) as client:
                primitive = make_contextual_translation_primitive(
                    self.port(client), context_history=lambda: history,
                    source_language="en", target_language="vi")
                return await primitive("Current.", allow_confirmed_product=True)

        self.assertEqual(asyncio.run(run()), {"text": "Current-target", "provider": "deepl"})
        self.assertEqual(len(captured), 1)
        self.assertEqual(str(captured[0].url), ENDPOINT)
        self.assertEqual(captured[0].headers["authorization"], AUTH)
        self.assertEqual(json.loads(captured[0].content), {
            "text": ["Current."], "target_lang": "VI", "context": "Prior one.\nPrior two."})
        self.assertEqual(history, [("Prior one.", "Old target one."),
                                   ("Prior two.", "Old target two.")])

    def test_empty_history_omits_context_and_preserves_client_lifetime_and_headers(self):
        captured = []
        request = TranslationRequest("Current.", "en", "vi", ())

        def handler(req):
            captured.append(req)
            return httpx.Response(200, json={"translations": [{"text": "Current-target"}]})

        async def run():
            async with httpx.AsyncClient(transport=httpx.MockTransport(handler),
                                         headers={"Authorization": AUTH}) as client:
                headers_before = dict(client.headers)
                result = await self.port(client)(request)
                self.assertFalse(client.is_closed)
                self.assertEqual(dict(client.headers), headers_before)
                await client.get("https://deepl.invalid/caller-ping")
                return result

        self.assertEqual(asyncio.run(run()), {"text": "Current-target", "provider": "deepl"})
        self.assertEqual(json.loads(captured[0].content), {"text": ["Current."], "target_lang": "VI"})
        self.assertEqual(captured[0].headers["authorization"], AUTH)
        self.assertEqual(len(captured), 2)
        self.assertEqual(captured[1].url.path, "/caller-ping")
        self.assertEqual(request, TranslationRequest("Current.", "en", "vi", ()))

    def test_invalid_request_fails_before_http(self):
        calls = []

        async def run():
            async with httpx.AsyncClient(transport=httpx.MockTransport(
                    lambda request: calls.append(request) or httpx.Response(200))) as client:
                port = self.port(client)
                for request in (None, TranslationRequest("Current.", "en", "ja", ()),
                                TranslationRequest("  ", "en", "vi", ()),
                                TranslationRequest("Current.", "en", "vi", (("bad",),)),
                                TranslationRequest("Current.", "en", "vi", (("", "target"),))):
                    with self.subTest(request=request), self.assertRaises(ValueError):
                        await port(request)

        asyncio.run(run())
        self.assertEqual(calls, [])

    def test_http_or_response_failure_is_finite_once_without_payload_leak(self):
        responses = [
            httpx.Response(500, text=MARKER), httpx.Response(429, text=MARKER),
            httpx.Response(200, content=MARKER.encode()),
            httpx.Response(200, json=[MARKER]), httpx.Response(200, json={}),
            httpx.Response(200, json={"translations": []}),
            httpx.Response(200, json={"translations": [None]}),
            httpx.Response(200, json={"translations": [{"text": " " }]}),
            httpx.Response(200, json={"translations": [{"text": 12}]}),
            httpx.Response(200, json={"translations": [{"text": "A"}, {"text": "B"}]}),
        ]

        async def run():
            for response in responses:
                calls = []

                def handler(request):
                    calls.append(request)
                    return response

                async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
                    with self.subTest(response=response), self.assertRaises(
                            (RuntimeError, ValueError)) as error:
                        await self.port(client)(TranslationRequest("Current.", "en", "vi", ()))
                    for private in (MARKER, AUTH, "diagnostic-path"):
                        self.assertNotIn(private, str(error.exception))
                self.assertEqual(len(calls), 1)

        asyncio.run(run())

    def test_read_timeout_has_one_attempt_and_no_raw_exception_text(self):
        calls = []

        def handler(request):
            calls.append(request)
            raise httpx.ReadTimeout(MARKER, request=request)

        async def run():
            async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
                with self.assertRaises(RuntimeError) as error:
                    await self.port(client)(TranslationRequest("Current.", "en", "vi", ()))
                self.assertNotIn(MARKER, str(error.exception))

        asyncio.run(run())
        self.assertEqual(len(calls), 1)

    def test_cancellation_propagates_without_late_result(self):
        async def run():
            started, release = asyncio.Event(), asyncio.Event()

            async def handler(request):
                started.set()
                await release.wait()
                return httpx.Response(200, json={"translations": [{"text": "Late"}]})

            async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
                task = asyncio.create_task(self.port(client)(
                    TranslationRequest("Current.", "en", "vi", ())))
                await asyncio.wait_for(started.wait(), 1)
                task.cancel()
                with self.assertRaises(asyncio.CancelledError):
                    await task

        asyncio.run(run())

    def test_redirect_is_not_followed_even_if_injected_client_follows_redirects(self):
        calls = []

        def handler(request):
            calls.append(str(request.url))
            return httpx.Response(301, headers={"Location": "https://other.invalid/private"})

        async def run():
            async with httpx.AsyncClient(transport=httpx.MockTransport(handler),
                                         follow_redirects=True) as client:
                with self.assertRaises(RuntimeError):
                    await self.port(client)(TranslationRequest("Current.", "en", "vi", ()))

        asyncio.run(run())
        self.assertEqual(calls, [ENDPOINT])

    def test_invalid_factory_dependency_or_config_has_zero_http_calls(self):
        for client in (None, object(), "not client"):
            with self.assertRaises(ValueError):
                self.port(client)
        calls = []

        async def run():
            async with httpx.AsyncClient(transport=httpx.MockTransport(
                    lambda request: calls.append(request) or httpx.Response(200))) as client:
                for config in (
                        {"endpoint": "", "target_language": "vi", "target_code": "VI"},
                        {"endpoint": ENDPOINT, "target_language": " ", "target_code": "VI"},
                        {"endpoint": ENDPOINT, "target_language": "vi", "target_code": 12}):
                    with self.subTest(config=config), self.assertRaises(ValueError):
                        make_deepl_context_port(client, **config)

        asyncio.run(run())
        self.assertEqual(calls, [])


if __name__ == "__main__":
    unittest.main()
