# SubDub realtime: explicit canonical no-speech must not stop the session

SPEC_ID=RT-STOP-DIAGNOSTICS
BASE_SHA=6ee5eda3d786bc7e9ce28f3950d55967921e8b1a
BRANCH=codex/subdub-stop-nospeech-20261202
SOURCE_SHA256=dabcc909ffd63e87cf5deb785478f2d30b2b076a50e478f65f9fec2f51003e81
TRACKER=manhtoangreensky-wq/toan-aas-standalone#675
TESTER=TESTER-RT-STOP-NOSPEECH-20261202,READY
PUSH_GATE=READY

## Actual trigger and cause

Web PR851 was merged/deployed at80d18067 and ordinary authenticated wallet/history
reads were accepted live. Bot remained6ee5eda3 and worker917155b1.
One genuine NASA14793 EN→VI protocol session ran2026-12-02T11:46:30–11:46:58Z.
It ingested136frames/27.2s, emitted5STT/5translations/4MP3/4acks, then stopped
with fatalREALTIME_PROCESSING_FAILED before the source completed.

The exact50s window had one accepted Web stream and six Bot HTTP200 chunk calls.
Finite diagnostics:last_event=none,complete0,pending2. Read-only/query_only
canonical last ASR attempt matches the fatal second18:46:58+07:
providerdeepgram,statusdeepgram_empty_transcript,benign detail "empty transcript".
That row is a global last attempt; attribution is one-stream plus matching-time
evidence, not an invented session-ID link.

The canonical primitive intentionally returns ok=false for that no-speech
category. The realtime adapter retained false and opt-in streaming raised
before its first STT event. Existing VAD-confirmed silence already uses an empty
successful no-op through the same real translation/TTS adapters.

## Minimal change and preserved behavior

Only the adapter's result classification changes. It accepts empty normalized
text only when raw ok is exactlyFalse,providerdeepgram,status exactly
deepgram_empty_transcript,and detail exactly "empty transcript".
Existing result construction preserves timestamps,language,provider and empty
text; error becomesNone for this explicit category.

No text/audio is fabricated. Empty translation/TTS retain their existing
zero-provider no-op path. Unknown empty,auth/quota/network/provider failures,
contradictory provider/detail and nonempty ok=false results stay failed.
Ordinary nonempty success,VAD,exception,no-provider and call flags are preserved.
No signature/dataclass/import/helper/dependency,provider selection/retry,
canonical/batch primitive,voice,pricing/settlement,auth/ENV,data,Web or worker
change is included. Runtime source is8added/1removed lines,167physical lines.

## Independent verification

Antigravity proposed tests and the exact small source replacement. Codex
independently inspected the content,applied tests before source,and ran:

- New physical RED:4failed/13passed/1dependency warning,exit1 in4.86s.
- New physical GREEN:17passed/1warning,exit0 in4.27s.
- Existing six-suite BASE:51passed/2failed/3warnings.
- Same six suites plus17new cases on candidate:68passed/2failed/3warnings,
  exit1 in7.70s;exact same two failures,NEW_FAILURES=0.
- Realtime acceptance script:23/23items passed,exit0.
- Deployment workflow hygiene:102tests,OK,exit0 in40.127s.
- py_compile bot.py,local_worker.py,the adapter and both tests:exit0.
- git diff whitespace check:exit0.
- Replacing precisely the proposed chunk with the old chunk restores every
  original source byte. Protected production modules have empty diff.

Both baseline failures are unchanged old tests:voice_vault_data keyword and
missing pytest-asyncio in this Windows environment. Tests are retained and no
package installed. No all-tests-green claim is made from this comparison.

The first test proposal exceeded its150line limit. Revised files measure93/124
lines. Two serialization/whitespace escapes in the returned proposal were
normalized before compilation;the original response is retained. No test
assertion was weakened. The real ASR/translation/TTS adapters are exercised;
external ASR is injected and translation/TTS provider resolvers raise if called.

## Current operations and original-feature comparison

Updated operations/current-vs-original pages are TAI-LIEU01/02; cases and the
independent Tester session are in KIEM-THU. The prior01/12 notes described
early events as undeployed and Web integration absent; they are historical.
Current Web already streams early events, but the observed Bot6ee5eda3 run
stopped on explicit no-speech.

Original acceptance remains the30/11Web handoff plan,sections5–9,and Issue675:
complete actual source,captions,Vietnamese audio,meaning95%,caption/voice latency,
three LIVE-A runs,other-language LIVE-B,10-minute LIVE-C,Studio/extension LIVE-D,
controls/reconnect/exports/accounting and production revision evidence.
The no-speech fix is one prerequisite. It does not lower or complete those gates.

## Delivery and live gate

At this report:local candidate verified;no new Bot PR/merge/deploy yet.
Full exact-head CI must run both new tests. Then normal merge and exact-SHA
Bot-only deploy with deploy_workers=false; independently check revision,source,
services,health and unchanged Web/worker.

One separately marked bounded NASA run follows verified delivery. Preserve the
previous one-attempt marker and do not blindly replay. Stop at the first new
fatal failure or source end plus at most15s. Validate actual post-silence speech,
returned audio,Stop/status and SRT/VTT; publish on the same Issue675 and Bot PR.
The earlier background playback used a data URI blocked by media CSP,so its
playback-rejection count is a harness limitation,not a Studio WebAudio failure.
LIVE_PASS=NO at this checkpoint. Offline PROVIDER_CALLS=0;WALLET_MUTATIONS=0.
The prior genuine-source run invoked real providers;exact count UNKNOWN.
