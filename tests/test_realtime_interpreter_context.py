"""Provider-free tests of context wiring, not translation-quality evidence."""

import asyncio
from dataclasses import FrozenInstanceError
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
try:
    from services.realtime_interpreter.context import make_contextual_translation_primitive
except ModuleNotFoundError as exc:
    if exc.name not in ("services.realtime_interpreter", "services.realtime_interpreter.context"):
        raise
    make_contextual_translation_primitive = None


class ContextBindingTests(unittest.TestCase):
    def setUp(self):
        if make_contextual_translation_primitive is None:
            self.fail("context binding not implemented")

    def bind(self, port, history, **kwargs):
        return make_contextual_translation_primitive(
            port, context_history=lambda: history, **kwargs
        )

    def test_prior_turn_is_consumed_separately_from_current_source(self):
        history = [("The speaker is Mai.", "Người nói là Mai.")]

        async def port(request):
            self.assertEqual(request.source_text, "She disagrees.")
            self.assertEqual(request.source_language, "en")
            self.assertEqual(request.target_language, "vi")
            subject = request.history[0][1].removeprefix("Người nói là ").rstrip(".")
            return {"text": f"{subject} không đồng ý.", "provider": "diagnostic-double"}

        primitive = self.bind(port, history, source_language="en")
        result = asyncio.run(primitive("She disagrees.", target_lang="vi",
                                       allow_confirmed_product=True))
        self.assertEqual(result, {"text": "Mai không đồng ý.",
                                  "provider": "diagnostic-double"})
        self.assertEqual(history, [("The speaker is Mai.", "Người nói là Mai.")])

    def test_history_is_frozen_before_await_and_not_committed_by_binding(self):
        history = [("Before.", "Trước.")]
        requests = []

        async def port(request):
            requests.append(request)
            history.append(("New.", "Mới."))
            await asyncio.sleep(0)
            self.assertEqual(request.history, (("Before.", "Trước."),))
            with self.assertRaises(FrozenInstanceError):
                request.source_text = "Changed."
            with self.assertRaises(TypeError):
                request.history[0][1] = "Changed."
            return {"text": "Sau.", "provider": "diagnostic-double"}

        asyncio.run(self.bind(port, history)("After."))
        self.assertEqual(history, [("Before.", "Trước."), ("New.", "Mới.")])
        self.assertEqual(requests[0].history, (("Before.", "Trước."),))

    def test_supplier_is_read_each_time_and_instances_do_not_share_context(self):
        received = []
        history_a = [("A.", "A-vi.")]
        history_b = []

        async def port(request):
            received.append(request.history)
            return {"text": "Current only.", "provider": "diagnostic-double"}

        a = self.bind(port, history_a)
        b = self.bind(port, history_b)
        asyncio.run(a("One."))
        history_a.append(("B.", "B-vi."))
        asyncio.run(a("Two."))
        asyncio.run(b("Other session."))
        self.assertEqual(received, [(("A.", "A-vi."),),
                                    (("A.", "A-vi."), ("B.", "B-vi.")), ()])
        self.assertEqual(history_b, [])

    def test_target_change_is_rejected_before_history_or_port_access(self):
        calls = []

        async def port(request):
            calls.append("port")
            return {"text": "Wrong.", "provider": "diagnostic-double"}

        def history():
            calls.append("history")
            return [("English.", "Vietnamese.")]

        primitive = make_contextual_translation_primitive(
            port, context_history=history, target_language="vi"
        )
        with self.assertRaises(ValueError):
            asyncio.run(primitive("New.", target_lang="ja"))
        self.assertEqual(calls, [])

    def test_invalid_source_or_history_never_calls_port(self):
        calls = []

        async def port(request):
            calls.append(request)
            return {"text": "Unexpected.", "provider": "diagnostic-double"}

        for source in (" ", "", None, 12):
            with self.subTest(source=source), self.assertRaises(ValueError):
                asyncio.run(self.bind(port, [])(source))
        for history in ([("source",)], [("", "target")], [("source", None)],
                        "not history", [(1, "target")]):
            with self.subTest(history=history), self.assertRaises(ValueError):
                asyncio.run(self.bind(port, history)("Current."))
        self.assertEqual(calls, [])

    def test_invalid_port_results_fail_without_retry_or_context_mutation(self):
        history = [("Before.", "Trước.")]
        for response in (None, "text", {}, {"text": "", "provider": "double"},
                         {"text": 12, "provider": "double"},
                         {"text": "bad", "provider": ""},
                         {"text": "bad", "provider": "double", "ok": False}):
            calls = []

            async def port(request):
                calls.append(request)
                return response

            with self.subTest(response=response), self.assertRaises(ValueError):
                asyncio.run(self.bind(port, history)("Current."))
            self.assertEqual(len(calls), 1)
            self.assertEqual(history, [("Before.", "Trước.")])

    def test_port_exception_propagates_once_without_fallback_or_history_write(self):
        calls = []
        history = []

        async def port(request):
            calls.append(request)
            raise RuntimeError("synthetic port unavailable")

        with self.assertRaisesRegex(RuntimeError, "synthetic port unavailable"):
            asyncio.run(self.bind(port, history)("Do not echo this."))
        self.assertEqual(len(calls), 1)
        self.assertEqual(history, [])

    def test_only_current_target_text_and_actual_port_provenance_are_returned(self):
        async def port(request):
            return {"text": "  Chỉ câu hiện tại.  ", "provider": "  diagnostic-double  ",
                    "unrelated": "must not leak"}

        result = asyncio.run(self.bind(port, [("Prior.", "Cũ.")])("  Current.  "))
        self.assertEqual(result, {"text": "Chỉ câu hiện tại.",
                                  "provider": "diagnostic-double"})

    def test_factory_rejects_invalid_dependencies_and_languages(self):
        async def port(request):
            return {"text": "Unused.", "provider": "diagnostic-double"}

        for kwargs in ({"translation_port": None, "context_history": lambda: []},
                       {"translation_port": port, "context_history": []},
                       {"translation_port": port, "context_history": lambda: [],
                        "source_language": ""},
                       {"translation_port": port, "context_history": lambda: [],
                        "target_language": None}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                make_contextual_translation_primitive(**kwargs)


if __name__ == "__main__":
    unittest.main()
