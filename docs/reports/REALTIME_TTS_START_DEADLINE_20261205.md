# Realtime TTS start wait correction — 05 December 2026

ROOT_SPEC_ID=RT-STOP-DIAGNOSTICS; SPEC_ID=RT-AUDIO-CLARITY retained.
Owner authority: “Duyệt sửa điều phối realtime-only”.
BASE_SHA=647daeee444cc8dedf84f0d62e5fbc32d2eb74ab.
Branch=codex/subdub-realtime-tts-start-budget-20261205.
HEAD_SHA=resolve from final PR; this is a prepush report, not runtime proof.
Master tracker=manhtoangreensky-wq/toan-aas-standalone#675; Bot evidence#1479.

## Root cause evidence, not acceptance

Actual NASA stream on 05 December ended normally, with9cues and0Xu settled.
Server elapsed150.094s met180s cap, but source36.753906s FAILED20s bound.
Client capture/elapsed99.9366% did not reproduce the old sample deficit.
First matching frame-send→TTS receipt9509.8ms; scheduled playback queue
20/2950.67/9454.67ms. These are not actual audible-onset or complete E2E.
Bot-window first two speech TTS stages6679.1/6015.5ms, next7 stages
322.1–576.2ms; two cold cascades each waited primary≈3802ms.
Window correlation is not individual session attribution or cost inventory.

## Minimal correction

One15-line block in `bot.py:realtime_dub_tts_bytes` transforms only candidate
timeout values for exact-dict, standard realtime affinity calls. New maximum
requested waits: ShopAIKey0.8s, Key4U/direct/Edge0.4s each, gTTS1.5s.
A successful known preferred backend retains its original full timeout.
Never increase an already smaller timeout; None and unknown future labels
are preserved. Current order, primitives, kwargs and returned status/audio
remain unchanged. No parallel race, prewarm or new retry.

Custom Vault, legacy/no-scope/dict-subclass, routes/auth/HMAC/schema,
provider/model identities, ENV, wallet/settlement/data, Web/worker and
finished product engines including locked Multi/SmartMulti are protected.
No signature changes or other runtime files changed.

## Verification

| Check | Observed result |
|---|---|
| Actual immutable BASE, new focused tests | 3 assertion failures/3 preservation passes in4.255s; no setup-error RED |
| Candidate focused suite | 6PASS, unchanged attempt suite9PASS |
| Six-file isolated regression | 65 passed in16.49s, exit0; network/database attempts0; no Bot runtime import |
| Independent Task/wait_for probe | Primary cancelled after0.8003s, ordered fallback PASS; maximum active1, remaining0 |
| Actual BASE comparison in same probe | Outer timeout2.0005s, only primary started, no fallback |
| Entire Bot inverse comparator | Remove new block+following blank; canonical Git LF bytes exactly equal BASE |
| Worker provenance | Snippet/test match accepted worker output after checkout newline normalization |
| Full Bot compile/AST and new-test compile | exit0; no Bot import or production execution |
| Existing workflow hygiene | 102 tests in57.206s, OK, exit0; temporary fixtures only |

Windows sandbox first prevented asyncio self-pipe setup (cancelled) and
Git Bash startup (58failures/2errors in102tests). Exact same hygiene suite
passed outside the restricted sandbox without source/test changes. The
realtime safety harness permits only the stdlib self-pipe loopback while
denying all external sockets and DB access; it observed68self-pipes.
These environmental failures are retained, not hidden or called product RED.

Actual commands and case mapping are in
`KIEM-THU/PHIEN-RT-TTS-START-DEADLINE-20261205.md`.
Prepush operations and original-feature crosswalk updated. Existing issue
templates and tester labels were verified; no duplicate tracker created.

## Safety and delivery gates

`asyncio.wait_for` waits for cooperative cancellation, not a hard wall bound.
Local cancellation does not establish remote cancellation or free billing.
This patch does not fix audio playback backlog, gTTS voice/gender support,
or establish original caption/voice latency, meaning, controls, holdout,
extension/R6/stability/receipt acceptance.

PROVIDER_CALLS=0; WALLET_MUTATIONS=0 for isolated verification.
Historical real test provider HTTP count/cost=UNKNOWN, not0.
DEPLOY=NO at report creation. LIVE_PASS=NOT_TESTED for this candidate.
Only proceed after exact-head CI/review, exact merged tree and fresh scoped
bot-only deploy guard (`deploy_workers=false`); verify runtime/source,
services/NRestarts/health separately. Goal remains ACTIVE/INCOMPLETE.
