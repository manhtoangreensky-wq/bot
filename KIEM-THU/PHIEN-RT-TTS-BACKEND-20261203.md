# Tester session RT-TTS-BACKEND-20261203

ROOT_SPEC_ID=RT-STOP-DIAGNOSTICS;SPEC_ID=RT-AUDIO-CLARITY.
STATUS=READY_FOR_PR_CI;FULL_GOAL=INCOMPLETE.
BASE_SHA=c444efa5933b61f8c5edcff3a8f07c12cb1537d4.
Branch=codex/subdub-tts-backend-observability-20261203.
Candidate identity=exact PR head returned by GitHub;do not callBASE changedHEAD.
Tracker=Bot#1479comment7367632645;master=Web#675comment7366939012.

## Scope and acceptance

One productionadapter+10lines INFO logging only,5allowedbackend labels plus
unknown andaudio0|1. No rawdetail/IDs/text/voice/audio/key/URL.
Preserve existing result.provider,kwargs/callcount/audio/duration/error/status,
canonicalproviderorder/fallback/model/voice/speed/timeouts/route/ENV/wallet.
No change inbot.py/providerhelpers/ASR/translation/context/lockedbatchengines.
Loggerfailuremustnot affect synthesis;noop/invalidvoice0primitivecalls.
Case source=DANH-SACH-CASE.md RT-TTS-BACKEND-01..04.

## Exact commands

```powershell
python -m pytest -q tests/test_p0_realtime_tts_backend_observability.py tests/test_p0_realtime_tts_cascade_and_error.py tests/test_p0_realtime_2x_settlement_and_binding.py tests/test_p0_realtime_stage_timing.py tests/test_p0_realtime_early_events.py tests/test_p0_realtime_no_speech_stream.py tests/test_p0_realtime_context_translation.py tests/test_realtime_interpreter_context.py tests/test_realtime_interpreter_deepl.py
python -m py_compile bot.py services/realtime_tts_adapter.py
git diff --check
```

Measured:RED10assertionfail/2preservationpass/0setup errors,exit1;
candidate74pass+38subtestspass,1existingdependencywarning,6.50s,exit0;
compilebot/adapterexit0,diffcheckexit0. FullrepositorypytestNOT_RUN.
Independentreview/targetrerun is recorded inPR/trackers,not replacedbyBuilder.
No externalprovider/productionDB/ENV/walletmutation inthese fixtures.

- [x] Targettestsandprotectedregression above passed locally.
- [x] Docs current/original behavior andcase source updated.
- [x] Independentreview0must-fix,target12pass0errors/3.44s/exit0.
- [ ] Exact PR-head CI.
- [ ] ExactSHA bot-onlydeploy/workersfalse afterfreshscopecheck.
- [ ] Anonymous finitebackendaggregate fromseparatelyboundednormalliveprobe.
- [ ] Originalfull streaming/meaning/latency/controls/LIVE-A/B/C/D.

Do not inferwhichHTTPcandidate timedout fromsuccessfulbackendlabel orretained
MP3codec. Do not call this measurement a backpressure/performancefix.
No directproviderprobe or unbounded live replay. No bulknewissues/Projects,
no authrefresh foroptionalProjectscope. Existing SubDub templates reused.
