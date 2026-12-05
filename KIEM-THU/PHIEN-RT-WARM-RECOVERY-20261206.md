# Tester RT-WARM-RECOVERY-20261206

Product=canonical Bot realtime only; Repo=manhtoangreensky-wq/bot.
ROOT_SPEC_ID=RT-STOP-DIAGNOSTICS; SPEC_ID=RT-AUDIO-CLARITY.
Historical deadline HANDOFF_ROUND=2 retained; conditional Sol xhigh takeover.
No third Antigravity attempt for that deadline acceptance.
BASE_SHA=4ece3a60b62e26587eebee615ac66304c019320c.
Branch=codex/subdub-warm-fallback-20261206.
HEAD=containing commit; exact SHA recorded on PR and existing trackers.
STATUS=OFFLINE_VERIFIED_LIVE_PENDING.

- [x] WARM-01 true coroutine/timer baseline1 assertion failure, candidate success.
- [x] WARM-02 cold and invalid preferences retain caps.
- [x] WARM-03 legacy/vault/kwargs/cancellation/all-noaudio unchanged.
- [x] WARM-04 original order/one call, whole-Bot inverse/compile/AST.
- [ ] WARM-05 CI/guarded bot-only delivery/runtime/installed real output.

Independent coordinator ran:
`python -B -m pytest -q -p no:cacheprovider
tests/test_p0_realtime_tts_warm_recovery.py
tests/test_p0_realtime_tts_start_deadline.py
tests/test_p0_realtime_tts_attempt_trace.py
tests/test_p0_realtime_tts_session_affinity.py`
31pass,1preexisting warning,28.45s,exit0. Interpreter was existing
D:/TOANAAS/standalone-tmp-venv/Scripts/python.exe.

Expected baseline21oldpass; new test10cases gives1fail/9pass before fix.
Do not replace wait_for with a fake in the new regression. A synthesized
audio result after0,6s is modeled availability, not real provider evidence.
Warm worst wait10,9s; existing bridge15s unchanged; no hard wallclock claim.
No provider/model/route/auth/ENV/wallet/price/settlement/data changes.
No paid retry, no skipped failed chunk, no fake audio or new provider.
PROVIDER_CALLS=0; WALLET_MUTATIONS=0; DEPLOY=NO; LIVE_PASS=NOT_TESTED.
