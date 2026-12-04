# SubDub realtime — session TTS recovery, 04/12/2026

ROOT_SPEC_ID=RT-STOP-DIAGNOSTICS; SPEC_ID=RT-AUDIO-CLARITY retained.
BASE_SHA=888e33ff22e4b49b5904fc510a4eb842a69b2380.
Branch=codex/subdub-tts-session-affinity-20261204.
Tracker=Bot#1479; full-goal authority/checklist=Web#675.
Status=OFFLINE_REVIEW_PASS_NOT_DEPLOYED_NOT_LIVE.

Owner explicitly reaffirmed autonomous execution within this existing goal.
The prior repeated policy-approval wait was redundant and is superseded.
No new permission is inferred for ENV/secrets, wallet/financial rules,
provider/model changes or completed Multi/Smart/product engines.

## Proven defect and bounded repair

A real foreign-video session produced nonzero PCM, English/Vietnamese
captions and a five-cue SRT, then closed4410/REALTIME_BACKPRESSURE/pending4.
Repeated canonical TTS attempts spent3.8s timing out the first candidate,
then other candidates failed before gTTS produced audio. Individual
failure reasons remain unknown; no HTTP/cost inventory is claimed.

Three production seams changed:

1. Streaming constructor supplies existing authenticated actor/session scope.
2. Existing adapter keeps a128entry/120sidle/LRU preference dictionary,
   keyed by actor/session/resolvedvoiceID/provider/language/gender/speed.
3. Canonical realtime TTS tries that session's previously successful backend
   first. If it fails, each other canonical candidate is tried once in its
   original order. Only real PASS+audio updates preference.

No new provider/model/timeout or parallel provider request. No audio/text
cache or content-specific branch. Custom Vault bypasses affinity at both
seams. Legacy JSON/WS and unscoped or unsupported primitives retain prior
behavior. Cancellation propagates; revision comparison preserves a newer
concurrent success; cache failures fall back to cold canonical execution.

## Verification evidence

- BASE new-target:2expected assertion failures/4preservation passes/3.40s.
  Earlier four fixture TypeErrors were corrected before this final RED;
  they were not attributed to product defects.
- Generic cache proposal:7tests/0fail/0.010s, independently run by coordinator.
- Candidate focused/regression:111pass+38subtests/13.95s, one existing
  Starlette multipart warning. Compile and diff check exit0.
- Independent Tester:19new tests/7.40s/0must-fix.
- Protected comparators: exact text outside the one Bot function;
  constructor-only exact restore for process-chunk service; exact AST outside
  adapter seams; CI equals BASE after removing one added focused command.
  Provider primitives, timeout constants, auth/body/HMAC/schema, settlement/
  wallet/ENV, batch engines, Web/worker unchanged.
- Full repository pytest was NOT_RUN; declared realtime suites were run.
  Shared legacy conftest imports the entire Bot; isolated commands use
  `--noconftest` without removing any route/adapter/product assertions.
  Default sandboxed test processes stalled before useful output; only exact
  owned test PIDs were stopped, then the same isolated tests ran outside
  sandbox. No production process was stopped.

Independent offline capacity fixture uses exact Web pipeline blob
`66cb07e7f5dabf072ebc1b80215d6241ae912101`, current extracted canonical
function and actual adapter/cache. Only provider I/O and ASR/translation
timings are synthetic; valid tiny synthetic WAV is decoded/parsed.

| Fixed synthetic policy | Ordered commits | First rejection | Peak pending / active |
|---|---:|---|---:|
| Cold per chunk / no scope | 16/16 | segment17at68s, pending4 | 4/2 |
| Session affinity | 150/150 | none | 3/2 |

Input horizon600s,4s intervals. Affinity drained603.25s; every segment>=3
called only the successful fake. Earlier candidates were called twice each
during overlapping cold starts. No candidate duplication or late unordered
commit was accepted. Final pending0.

This cold-policy comparison uses current code without scope, not the whole
immutable BASE tree. After rejection the fixture drains accepted jobs;
production gateway cancellation is not simulated. It proves the stated
offline workload only, not real provider availability/latency/voice quality.

Capacity JSON SHA256:
`312249eaede76de6b3db47982d0b3130a205911b6da90426007e181aebcc4f42`.
Verifier SHA256:
`1b14dd4d99b56854c51c5e1268dda64bf79ea7a37cb82f4dd9a2879f82a74a1c`.
Local shared-workspace evidence:
`outputs/subdub-live-20261201/TTS-AFFINITY-CAPACITY-RESULT-20261204.md`,
`TTS-AFFINITY-CAPACITY-EVIDENCE-20261204.json`, `verify-tts-affinity-capacity.py`.

## Delivery and acceptance still required

- [ ] Exact-head full CI; one PR; tested/merged tree equality.
- [ ] Existing exact-SHA bot-only workflow with deploy_workers=false.
- [ ] Actual runtime/source/services/NRestarts/health, Web/worker unchanged.
- [ ] Bounded visible foreign-video run; real captions/audio/export inspected.
- [ ] All original full-goal acceptance: meaning, latency, audio clarity,
  volume/CC/hotvoice, holdouts, extension parity, stability and final reports.

gTTS still does not accept a selected voice/gender. Cold warm-up may remain
slow. No full quality/latency/voice claim is made from this recovery patch.

TASK=RT-AUDIO-CLARITY session TTS recovery, offline review passed
HEAD_SHA=resolve from exact PR head/CI; no self-referential commit SHA invented
FILES_CHANGED=three runtime seams; focused tests/oneCIcommand/currentdocs/Tester/report
TESTS=111pass+38subtests;independent19pass;helper7pass;compile/diff/scope exit0
BASELINE_FAILURES=2expectednew-targetassertions;entireBASEregressionNOT_RUN
BRANCH_FAILURES=0in declared suites
NEW_FAILURES=0observed existing-suite failures;not an entire-repository comparison
PROTECTED_COMPARATORS=exacttext/ASToutsideallowlist;provider/wallet/auth/schema/ENV/batch unchanged
PROVIDER_CALLS=offlineexternal0
WALLET_MUTATIONS=0
DEPLOY=NO
LIVE_PASS=NOT_TESTED
BLOCKERS=CI/delivery/live/fullgoal acceptance remain
LESSON_CANDIDATE=NONE
