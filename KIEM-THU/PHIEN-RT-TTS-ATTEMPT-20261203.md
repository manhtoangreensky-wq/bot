# Tester RT-TTS-ATTEMPT-20261203

ROOT_SPEC_ID=RT-STOP-DIAGNOSTICS;SPEC_ID=RT-AUDIO-CLARITY.
BASE_SHA=5821ae1104d5583ed679889e52ce3b376906779e.
Branch=codex/subdub-tts-attempt-trace-20261203.
STATUS=READY_FOR_PR_CI;FULL_GOAL=INCOMPLETE.
Candidate identity=exactPRheadreturnedbyGitHub;BASE isnotcandidateHEAD.
Tracker=Bot#1479comment7374671356;master=Web#675comment7366939012.

## Scope

Only inline diagnostic statements inside `realtime_dub_tts_bytes` in bot.py.
No helper/provider/route/engine change. Fixed backend/outcome enum; measured
nonnegative finite elapsed only; unavailable clock emits no invented zero.
Cancel/result/call-order/kwargs/timeout/custom-vault policy must remain exact.
No text/voice/IDs/raw detail/key/audio/URL in events.

## Commands

```powershell
python -m unittest discover -s tests -p test_p0_realtime_tts_attempt_trace.py -v
python -m pytest -q tests/test_p0_realtime_tts_backend_observability.py tests/test_p0_realtime_tts_cascade_and_error.py tests/test_p0_realtime_2x_settlement_and_binding.py tests/test_p0_realtime_stage_timing.py tests/test_p0_realtime_early_events.py tests/test_p0_realtime_no_speech_stream.py tests/test_p0_realtime_context_translation.py tests/test_realtime_interpreter_context.py tests/test_realtime_interpreter_deepl.py
python -m py_compile bot.py tests/test_p0_realtime_tts_attempt_trace.py
git diff --check
```

Fresh baseline:9tests,7missing-logassertionfailures/2preservationpass,
0setuperrors,4.075s,exit1. Candidate9pass/0fail,4.071s,exit0.
First interrupted run is NOT evidence of RED; actual RED above is terminal.
Original AGY test artifact preserved; integration corrects missing exact
provider kwarg names and limits AST parsing to one real source function.
No realprovider/DB/ENV/wallet calls in these fixtures.
Regression74pass+38subtest/11.92s/1existingpython_multipartwarning,exit0.
Independenttarget9pass/4.436s/exit0/0must-fix;compile0/diff0.
Scopecomparator restores exactbaselinefunctionAST and textoutsidefunction.

- [x] Target RED/GREEN.
- [x] Protected comparator, regression, independent review.
- [x] Before-push current/original docs and Tester dossier fully reviewed.
- [ ] Exact PR-head CI, guarded merge, exact-SHA bot-only/workersfalse deploy.
- [ ] Current runtime/source/health verified independently.
- [ ] Separate bounded normal-UI attempt-outcome sample.
- [ ] Original full live meaning/latency/voice/controls/stability acceptance.

Logging is not the performance/voice fix. Do not tick LIVE from unit/merge/
deploy or backend audio flag. Keep known gTTS voice-selection gap explicit.
