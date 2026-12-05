# Tester RT-TTS-START-DEADLINE-20261205

ROOT_SPEC_ID=RT-STOP-DIAGNOSTICS; SPEC_ID=RT-AUDIO-CLARITY unchanged.
BASE_SHA=647daeee444cc8dedf84f0d62e5fbc32d2eb74ab.
Branch=codex/subdub-realtime-tts-start-budget-20261205.
HEAD_SHA=resolve from final commit/PR, never invent a precommit SHA.
Status=OFFLINE_VERIFIED_READY_FOR_CI; not LIVE/whole-goal acceptance.
Case source=DANH-SACH-CASE.md/START-01..07; master=Web#675, Bot#1479.

## Scope and protected comparators

Only one 15-line transformation in `bot.py:realtime_dub_tts_bytes`, one
new test file and one explicit CI command. Operations/crosswalk/case updates
describe this narrow correction only. Preserve routes, auth/HMAC, schema,
ENV/secrets, wallet/settlement, current provider/model/callable/voice kwargs,
Web/worker and all completed product engines, including Multi/SmartMulti.
Strip marked block plus its following blank line: canonical Git LF bytes
of the entire Bot must equal BASE. Do not normalize/write the checkout.

## Offline commands and observed results

```text
python -m unittest discover -s tests -p test_p0_realtime_tts_start_deadline.py -v
python -m pytest --noconftest -o addopts= -p no:cacheprovider -q tests/test_p0_realtime_tts_start_deadline.py tests/test_p0_realtime_tts_attempt_trace.py tests/test_p0_realtime_tts_session_affinity.py tests/test_p0_realtime_tts_preference_safety.py tests/test_p0_realtime_tts_backend_observability.py tests/test_p0_realtime_early_events.py
python scripts/check_bot_source_compile.py
git diff --check
```

Coordinator used the existing Python environment under the task workspace
`outputs/subdub-live-20261201/PR863-OTEL-QA-20261205/Scripts/python.exe`.
The six-file command ran inside `run-rt-tts-deadline-safe-regression.py`:
65 passed in 16.49s, exit0; network/database attempts0, Bot runtime not
imported, providers0/wallet0. Windows stdlib asyncio self-pipe68 permitted,
no other connection permitted. Sandbox-only self-pipe setup hangs were
cancelled; they are not product failures or counted as passing suites.

Focused RED on immutable BASE:3 assertion fail/3 preservation pass/4.255s.
Focused candidate6PASS; unchanged attempts9PASS. Reviewer separately ran
all six unchanged cases with a timer-only no-I/O loop (6PASS/3.766s).
Independent actual Task/wait_for probe: cooperative primary cancelled in
0.8003s, ordered fallback PASS/max_active1/remaining0. Actual BASE source
stayed in primary until outer2.0005s timeout; no fallback.
No wrapper failure from an initial extra-blank-line comparator was hidden;
corrected comparator/probe completed exit0. No product/test changes by reviewer.

Coordinator full-source inverse + worker snippet/test exact (canonical LF),
full compile/AST/test compile: exit0. Candidate Bot canonical SHA256
`43df4230bf8b693ccec4f59df1b27d6bb3ad0877025ec01fc44686224444cca2`.

## Acceptance and delivery

- [x] START01–05 have coordinator commands and independent review evidence.
- [ ] Exact-head full CI and merged-tree comparison.
- [ ] Bot-only exact-SHA deploy, `deploy_workers=false`; no unrelated delta.
- [ ] Runtime SHA/source/services/NRestarts/health verified independently.
- [ ] START07 actual authorized foreign-video output after delivery.
- [ ] Original quality, caption/voice latency, controls, holdout/stability,
  extension, R6 and receipts remain measured separately in master Web#675.

## Risks and measurement limits

wait_for is cooperative, not a hard bound when a callee delays cancellation.
Local cancellation is not evidence that remote work/billing ceased.
Known preferred retains full timeout; do not claim every call has0.8s cap.
No extra/racing/prewarm calls; existing candidates remain serial. Synthetic
timing does not prove production audible onset. gTTS voice/gender limitation
and actual audio playback backlog remain unresolved by this patch.

No new native capture/live replay is authorized merely by these test results.
Use the existing Owner-approved finite live acceptance contract after
delivery, revalidate idle state and preserve authenticated product tabs.
