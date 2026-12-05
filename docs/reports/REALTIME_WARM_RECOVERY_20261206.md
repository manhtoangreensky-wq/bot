# Realtime warm fallback — pre-push report

TASK=RT-AUDIO-CLARITY/TTS-WARM-RECOVERY, same Web675/Bot1479.
BASE_SHA=4ece3a60b62e26587eebee615ac66304c019320c.
Branch=codex/subdub-warm-fallback-20261206; exact HEAD in PR.

One runtime condition and a short comment change only standard realtime
warm recovery budgets. Learned canonical affinity retains original finite
budgets for fallback after its preferred backend fails. Cold startup caps,
legacy/dict subclass/vault, provider/model/order/kwargs, cancellation,
auth/route/wallet/ENV and finished engines stay unchanged.

Baseline existing21pass. New real-timer regression1fail/9pass demonstrates
Edge audio ready at0.6s cancelled by0.4s cap after actual affinity learning.
Final31pass; independent root31pass28.45s. One python_multipart warning
matches baseline. Tests use provider stubs, no Bot import/network/database.

Review: no extra provider attempt/race/hedge or false completed audio.
Whole-Bot inverse canonical LF equals BASE hash
43df4230bf8b693ccec4f59df1b27d6bb3ad0877025ec01fc44686224444cca2.
Only previous warm-failure budget oracle test5 changes; all other original
test source is preserved. Full Bot compile/AST and diffcheck passed in builder.
Root independently repeats comparator/compile before push.

Tradeoff: preferred-gTTS all-fail warm wait budget10.9s versus5.5s before.
Existing Web bridge15s stays fixed. This does not guarantee an external
outage can recover or prove the Owner's exact failed-session cause.
Historical window failure after translation and timed-out attempts is
consistent with this boundary, but multiple streams limit attribution.

Operations: TAI-LIEU/01-NGHIEP-VU-VAN-HANH.md.
Initial/current crosswalk: TAI-LIEU/02-CHUC-NANG-GOC-VA-HIEN-TAI.md,
based on actual affinity/deadline source contracts, not invented inventory.
Independent Tester session RT-WARM-RECOVERY-20261206:
KIEM-THU/PHIEN-RT-WARM-RECOVERY-20261206.md. Cases WARM-01–05 in source
case list. Existing tracker/templates reused; no competing Projects/issues.
CI adds only this new behavioral test command; deploy workflow unchanged.

PUSH_GATE=READY after root comparator/compile; not LIVE acceptance.
PROVIDER_CALLS=0; WALLET_MUTATIONS=0; DEPLOY=NO; LIVE_PASS=NOT_TESTED.
