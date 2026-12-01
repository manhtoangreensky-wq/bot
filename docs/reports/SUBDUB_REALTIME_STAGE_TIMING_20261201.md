# SubDub realtime: first real output and bounded latency diagnosis

## Scope and source

2026-12-01, Asia/Saigon. Tracker: standalone Web issue675 and PR836.
Bot baseline/runtime `917155b1a80f6271592c28bc7d2848b7a73f58d3`.
Web deployed PR836 `d1e8d017958423c28102a486482ba36bad2a8902`,
Web deploy46649342990 SUCCESS. This Bot patch is **logging-only**.

The runtime source change adds15 lines inside
`services/copyfast_realtime_translate.py:internal_process_realtime_chunk`.
It records monotonic ASR/translation/TTS/total duration and input-audio duration.
Only finite mode labels and numeric values are logged. No IDs, text, audio,
tokens or balances. Provider calls, event payload/order, auth, voice selection,
settlement and all batch engines remain unchanged.

## Actual production video evidence

Source: official NASA SVS14793,81.748333s English clip
`Plunge_BTS_Reel_Captions_FINAL.mp4`.
Mode: English → Vietnamese, LIVE_DUB_BILINGUAL, real Chrome.
Create-session HTTP200 at `2026-12-01T13:36:08.233761Z`.
Stream accepted `13:38:14.175476Z`.

Visible UI showed real English and Vietnamese text, including:

> All of the mathematical challenges at the event horizon.

> Tất cả những thách thức toán học tại chân trời sự kiện.

The exact stream's persisted session was independently read using SQLite
`mode=ro` and `query_only=ON`, never changing DB/role/ledger/balance:

| Field | Actual record |
|---|---:|
| State | ended |
| Input audio | 149000ms, including pre-roll silence |
| Last processed sequence | 745 |
| Successful Bot bridge returns | 37 |
| Final non-empty text segments | 16 |
| Settled blocks | 2 |
| Settled Xu | 0 |
| Stop API | HTTP200 at13:41:32.994397Z |
| Segments JSON SHA256 | 7191efe6ffc6c6a2700469d5dcdbae5015de3e90f3ecd4bad638981ac63aba24 |

No new live session/provider call was made to collect this read-only evidence.
The original live test did invoke real processing; its exact external provider
request count is **UNKNOWN**, not0. No manual wallet mutation was performed.

### Incomplete and failed acceptance

- ASR incorrectly produced "Shooters" where official source says "computers",
  causing an incorrect Vietnamese fragment. Quality acceptance is **NOT_PASS**.
- The observed translated captions lag the source. Exact end-to-end p50/p95 is
  **NOT_MEASURED**; Bot access-log completion gaps are not per-stage timings or
  individually session-attributed. They must not be presented as latency proof.
- Source hard-cuts at4-second boundaries and awaiting ASR→translation→TTS before
  replying are source facts, not proof of the slowest external stage.
- Owner did not confirm hearing the audio. TTS audibility is **NOT_VERIFIED**.
- Browser export timed out/detached; no downloaded SRT was verified.
- One session-scoped unexpected-error log exists near Stop; exact cause remains
  unclassified. Stop nevertheless returned200 and persistent state is ended.
- LIVE-A repeat/quality, LIVE-B/C/D, export and stability gates remain open.

## Tests and baseline comparison

`python -m pytest -q tests/test_p0_realtime_stage_timing.py`:
the first4 functional/privacy cases failed on baseline with missing timing logs
after correcting one test fixture's required voice metadata. No product source
was changed before the expected RED. After the15-line implementation,
those4 cases passed. Added LIVE_DUB and denied-auth comparators.

Combined eight-file realtime test command: **39 passed,5 failed** in6.80s.
The new file contributes6 passing cases. Immutable baseline module loaded in RAM,
same environment and seven existing files: **33 passed,5 failed** in6.06s.
The same failures and messages appear on both:

1. `test_session_srt_and_vtt_export`: obsolete missing requesting_owner_id.
2. `test_voice_resolution_authority`: obsolete voice_vault_data parameter.
3. `test_end_to_end_realtime_pipeline_mocked`: local environment lacks async plugin.
4. `test_stream_token_generation_and_verification`: obsolete missing expires_at.
5. `test_session_creation_and_retrieval`: direct call leaves FastAPI Depends unresolved.

**NEW_FAILURES=0** for the comparable run; this is not an all-tests-green claim.
No old assertions or tests were removed. Compile and diffcheck passed.
The new6-case test is connected to the existing realtime CI gate.

The focused five-file command completed **36 passed,0 failed** in5.21s.
The production CI realtime acceptance script completed **all23 items passed**.
Deployment workflow hygiene completed **102 tests,OK** in53.274s.
An AST comparator recursively removes only timestamp assignments and the one
diagnostic log, then proves the entire source module identical to baseline.
No response/event/provider/settlement/auth logic differs outside those nodes.

## Ordered remaining work

- [x] Prove authenticated admission, actual capture, transcript and translation.
- [x] Confirm real session ended and test settlement amount.
- [x] Add behavior-neutral private timing diagnostics with RED/GREEN evidence.
- [ ] Exact-head CI and independent diff review.
- [ ] Review runtime/main delta before any Bot-only logging rollout; workers stay unchanged.
- [ ] Collect actual stage timings during a bounded, authorized live test.
- [ ] Fix only the measured bottleneck and recheck real output, quality and latency.
- [ ] Verify audible Vietnamese audio and downloaded SRT/VTT/JSON.
- [ ] Complete the original acceptance matrix; do not close the goal from logging/CI alone.
