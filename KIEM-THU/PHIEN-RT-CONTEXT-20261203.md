# Tester session RT-CONTEXT-BOT-20261203

ROOT_SPEC_ID=RT-STOP-DIAGNOSTICS; SPEC_ID=RT-AUDIO-CLARITY.
STATUS=READY_FOR_PR_CI; FULL_GOAL=INCOMPLETE.
Tracker: manhtoangreensky-wq/bot#1479.
Master acceptance: manhtoangreensky-wq/toan-aas-standalone#675.
BASE_SHA=bd17f16f5d5242a238efacc9d937d2d0a03539ad.
Branch=codex/subdub-context-admission-20261203.
Candidate identity: exact PR head returned by GitHub; before commit use
checkpoint7363319643 source hashes, not BASE as the changed HEAD.

## Scope, cases and commands

Case source: `DANH-SACH-CASE.md`, CTX-B1..B5. Existing handler+32/-2;
new services/realtime_context_translation.py and realtime_interpreter package,
plus three test files. Context/DeepL ports moved from this task's pilot without
rewriting logic. Resolve only already-loaded canonical Bot; no new registry.

```powershell
python -m pytest -q tests/test_p0_realtime_context_translation.py tests/test_realtime_interpreter_context.py tests/test_realtime_interpreter_deepl.py tests/test_p0_realtime_early_events.py tests/test_p0_realtime_stage_timing.py tests/test_p0_realtime_no_speech_stream.py
python -m py_compile bot.py services/copyfast_realtime_translate.py services/realtime_context_translation.py services/realtime_interpreter/__init__.py services/realtime_interpreter/context.py services/realtime_interpreter/deepl.py tests/test_p0_realtime_context_translation.py tests/test_realtime_interpreter_context.py tests/test_realtime_interpreter_deepl.py
git diff --check
```

Expected focused result:58passed,38subtests,0failed,1existing warning.
Baseline29passed; initial new12failed before integration; migrated17passed.
Independent Bot review:0must-fix,read-only,not independent test rerun.
Full repository tests NOT_RUN. No provider/wallet/ENV/production DB mutation.

- [x] Strict optional bounded signed context;unsupported mode/whitespace blocked.
- [x] Canonical actual adapter/DeepL request and diagnostic interfaces retained.
- [x] Policy/HTTP failure finite,no fallback;empty/no-speech zero-call.
- [x] Legacy exact eventshape and context-only version1 acknowledgment.
- [x] bot.py/providers/ASR/TTS/voice/Multi/Smart/wallet/auth/ENV unchanged.
- [x] Actual cross-repo TCP5/HMAC5,TTSoverlap,5commit/ACK,cleanup0.
- [ ] Exact PR-head CI.
- [ ] Separate authorized release:Bot consumer before Web requires version1.
- [ ] Original genuine streaming/meaning/audio/latency/controls/LIVE-A/B/C/D.

## Evidence and safe reporting

Issue675 checkpoint7363319643 contains report and evidence JSON; artifact SHA256
`5657e2dcc4dd771a4f9f77c87da730313ac8ddd004e8d48a04e1bc07feb3f608`.
Synthetic TTS bytes and server diagnostic42timestamps are not real media
or source-end→browser render/playback latency. Do not lower original criteria.
Use existing SubDub bug template with exactHEAD/command/exit/failedcase and
sanitized evidence;no token/key/customer text. Do not open bulk issues/Projects
or reauthenticate for optional Project scope. Missing live proof remains open.
