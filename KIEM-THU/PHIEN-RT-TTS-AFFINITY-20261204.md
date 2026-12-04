# Tester RT-TTS-AFFINITY-20261204

ROOT_SPEC_ID=RT-STOP-DIAGNOSTICS; SPEC_ID=RT-AUDIO-CLARITY.
BASE_SHA=888e33ff22e4b49b5904fc510a4eb842a69b2380.
Branch=codex/subdub-tts-session-affinity-20261204.
HEAD_SHA=resolved by candidate commit/PR; no invented precommit SHA.
Status=INDEPENDENT_OFFLINE_REVIEW_PASS; not LIVE/accepted.
Tracking=Bot#1479, master Web#675. Case source=DANH-SACH-CASE.md/AFFINITY01..07.

Allowed: three realtime seams, focused tests, one explicit CI command, current
operations/original-feature comparison and this Tester session. Protected:
provider primitive bodies/models/kwargs/timeout, custom/legacy, auth/HMAC/
schema/routes, wallet/settlement/ENV, completed batch engines and Web/worker.

## Commands (offline only)

```powershell
D:\TOANAAS\standalone-tmp-venv\Scripts\python.exe -m pytest --noconftest -q tests/test_p0_realtime_tts_session_affinity.py tests/test_p0_realtime_tts_preference_safety.py tests/test_p0_realtime_tts_attempt_trace.py tests/test_p0_realtime_tts_backend_observability.py tests/test_p0_realtime_early_events.py tests/test_p0_realtime_context_translation.py tests/test_realtime_interpreter_context.py tests/test_realtime_interpreter_deepl.py tests/test_p0_realtime_stage_timing.py tests/test_p0_realtime_asr_no_speech.py tests/test_p0_realtime_no_speech_stream.py
D:\TOANAAS\standalone-tmp-venv\Scripts\python.exe -m py_compile bot.py services/realtime_tts_adapter.py services/copyfast_realtime_translate.py
git diff --check
```

Observed candidate:111pass+38subtest/13.95s,1existing multipart warning.
Baseline new-target RED2assertionfail/4preservationpass/3.40s.
Cache-failure guard RED1/12pass before correction.
No test weakened to accept a mock output; external provider boundaries only.

## Required evidence

- [x] AFFINITY01–06 unit/regression and source comparison observed by coordinator.
- [x] Independent19tests/7.40s/0must-fix; actual-pipeline150segments600s
  virtualfixture noBusy/ordered150commits; cold counterfactual rejects17at68s.
- [ ] Exact-head CI and merged tree match.
- [ ] Scoped bot-only workers=false deploy/runtime/source/services/health.
- [ ] AFFINITY07 bounded visible video test, inspect actual captions/audio/SRT.
- [ ] Original full goal matrix (meaning/latency/volume/CC/hotvoice/holdouts/
  extension/stability) checked separately; no waiver from this isolated repair.

Evidence directory in task workspace:
outputs/subdub-live-20261201; master ACCEPTANCE-LEDGER.md.
PROVIDER_CALLS=0 and WALLET_MUTATIONS=0 for these isolated commands.
Actual provider test needs normal authorized product path, not direct probes.
