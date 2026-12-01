# SubDub realtime — opt-in early events, not yet LIVE

TASK=RT-EARLY-EVENTS-A.
BASE_SHA=d3f2e13fc501d87699cd111f6a2729e8bfb307c4.
Branch=codex/subdub-realtime-early-events-20261201.
Web tracker: manhtoangreensky-wq/toan-aas-standalone issue675/PR836.

## Evidence and contract

Measured production mode/window aggregate after logging PR1476:
7 records with translation_ms>1 OR tts_ms>1; each4s audio; all7 slower
than audio duration. Median ASR1735.9ms,translation1135.7ms,TTS2883.9ms,
total6083.8ms,max6279.1ms. These are not session-attributed browser end-to-end
percentiles. The latest bounded NASA playback48.186383s stopped successfully:
HTTP200 at2026-12-01T14:45:55.595043Z; exact persisted recordended,7segments.
Input152000ms includes pre-roll; do not confuse input with source playback.

Bot and Web source wait for the complete sequential ASR/translation/TTS result.
This first dependency only introduces Bot early events. Web integration,
bounded overlap and all actual quality/audio/latency acceptance remain open.

## Candidate behavior

- Same authenticated internal process-chunk route.
- `stream_events` defaultsfalse: legacy JSON fields/events remain unchanged.
- Opt-intrue is inside the HMAC-signed body, not an unsigned query override.
- Bearer/HMAC/actor/mode/customvoice checks complete before opening streaming.
- NDJSON yields actualstt.final,translation.final,tts.audio in order.
- Only full successful execution ends withchunk.complete containing exact
  session/segment/sequence. Safechunk.error contains no raw upstream details.
- Failed ASR is failure even when upstream supplies no diagnostic string.
  Explicit successfulno-speech is a no-op through canonical empty-text adapters;
  an unknown empty failedASR is not asserted to be silence or provider success.
  Future Web integration must not add an automatic paid retry loop for empties.
- No background worker: closing/cancelling consumer cancels remaining stages.
- Provider choices, voice arguments, pricing/settlement and batch engines unchanged.

## RED/GREEN and regression evidence

All provider adapters replaced only at external seams; no real provider calls.

- Initial12case file:10failed/2passed on unchanged source (exit1), proving the
  missing early transport, then18combined passed with existing timing tests.
- Review reproduced failedASR/no-detail falsecompletion; new focused RED1failed,
  then fixed by checking adapterok rather than diagnosticstring.
- Final19case file against immutablebaseline loaded in RAM:15failed/4passed,
  exit1. Every streaming behavior is absent on baseline; no production source
  files replaced to obtain RED.
- Finalfocused group earlyevents/stagetiming/ingress/2x-binding:
  31passed,1dependencydeprecationwarning,exit0.
- Canonical realtime acceptance script:all23items passed,exit0.
- Exact same surrounding regression group on baseline and candidate:
  15passed/1failed each,exit1. Sole failure
  `test_session_srt_and_vtt_export` still calls owner-scopedexport without
  requesting_owner_id; test is unchanged, not weakened. NEW_FAILURES=0.
- py_compile services/copyfast_realtime_translate.py bot.py local_worker.py:
  exit0;diffcheckexit0.
- ASTcomparison:52top-levelgatewaynodes outside request/route/eventgenerator
  unchanged;protectedengine/provider/worker/adapter/sessionpaths have emptydiff.
- `python -m unittest tests/test_deploy_vps_workflow_hygiene.py`:
  102testsOK,exit0,52.915s. Earlier invocation mistakenly included two nonexistent
  test filenames; those loadererrors were a command mistake, not product failures.
- Independent read-only review found the ASR detail issue above; no other
  concrete defect. Parent added actualHMAC,ASGI cancellation and no-speech tests.

## Tester handoff and original-document reconciliation

Reuse existing SubDub issue templates, lifecycle/severity labels, and Webissue675.
CasesRT-EARLY-01/RT-EARLY-LIVE-01 live inKIEM-THU/DANH-SACH-CASE.md.
No duplicateissues orProjects created. OptionalProjects listing lacksread:project;
authentication is preserved and no re-login/scope expansion is necessary.
TAI-LIEU operating/current-vs-original pages now distinguish oldJSON,
candidateNDJSON and unprovenproduction. Original live acceptance is unchanged.

## Delivery and remaining work

MERGE=NOT_YET;DEPLOY=NO;LIVE_PASS=NO.
No new playback/provider test, manualwalletmutation, ENV or data change.
Protected bot.py/providers/worker/adapters/session files have emptydiff.
This seam alone does not remove Web serial waiting, fix hard4s sentence cuts,
correct mistranslations, prove audibleTTS or supportJSONexport.

- [x] Source diagnosis and bounded contract.
- [x] Bot earlyevents RED/GREEN, genuineHMAC, ASGI, cancellation and legacy tests.
- [ ] ExactheadCI and sequential merge.
- [ ] Web strictstream parser and bounded ordered pipeline.
- [ ] ExactSHA deliveries with drift/source/service/health checks.
- [ ] Actualvisiblevideo and originalLIVE-A/B/C/D acceptance.
