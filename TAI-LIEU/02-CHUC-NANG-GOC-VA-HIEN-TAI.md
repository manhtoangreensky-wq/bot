# Product Video: chức năng gốc và hiện tại

## Realtime warm recovery — 06/12/2026

Nguồn gốc: contract affinity04/12 và deadline05/12 ngay dưới đây.
Không mở lại engine đã khóa; đây chỉ là điều kiện ngân sách chờ realtime.

| Hợp đồng/nhận định gốc | Điều chỉnh đã kiểm offline | Bằng chứng/giới hạn |
|---|---|---|
| “Backend đã thành công trong phiên giữ timeout cũ đầy đủ” | Giữ affinity ưu tiên; sau lỗi, các fallback cũng nhận ngân sách hữu hạn gốc | Real0,6s Edge RED do0,4s → GREEN |
| Cold standard cần tới fallback sớm | Không đổi cold cap | Test empty/unknown/int/list affinity và budget cũ |
| Mỗi candidate tối đa một lần, không race/retry | Giữ đúng thứ tự và số lần | Real recovery/cancellation/all-empty tests |
| Legacy/Custom Vault/voice kwargs phải ổn định | Không đổi | Bộ31test, whole-Bot inverse |
| Timeout thấp đồng nghĩa dịch ổn định | Sai: timeout có thể hủy audio hợp lệ đang được tạo | Baseline thực1 assertion failure, không phải lỗi import/fixture |
| Offline GREEN chứng minh LIVE hết lỗi | Không đúng; exact provider/session/installed Chrome vẫn cần kiểm chứng | Không provider/job/charge trong test |

Ngân sách warm toàn-fail gTTS10,9s là đánh đổi có chủ đích, không được giữ
claim toàn cascade5,5s. Cold/legacy/vault budgets vẫn như contract trước.

## Realtime: thời hạn chờ TTS đầu phiên — 05/12/2026

Nguồn gốc: plan 30/11 ở Web#675, contract realtime 03/12 và mục affinity
04/12 bên dưới. Owner nay duyệt điều phối deadline riêng realtime; không
mở khóa Voice/Music/Image/Video/file-SubDub/Multi/SmartMulti.

| Contract/nhận định trước | Candidate hiện tại | Bằng chứng/giới hạn |
|---|---|---|
| Affinity giữ nguyên mọi timeout và có thể vẫn cold chậm | Riêng exact-dict standard realtime mới cap 0,8/0,4/0,4/0,4/1,5s; preferred giữ full budget | 6 focused tests; đây là amendment Owner đã duyệt, không sửa provider |
| Legacy, Custom Vault và kwargs vẫn nguyên | Tiếp tục giữ nguyên; cap chỉ đổi tuple timeout trước vòng lặp cũ | 65 regression; bỏ khối mới khôi phục toàn Bot ở Git LF |
| Capture thiếu mẫu là nguyên nhân duy nhất | Lượt mới capture/elapsed 99,9366%; upstream 9.509,8ms và queue 9.454,67ms vẫn xảy ra | Không tái hiện deficit cũ; không suy mạng luôn tốt |
| Đặt timeout là bảo đảm latency toàn phiên | Không đúng; cancellation có thể chậm và queue phát vẫn chưa sửa | Probe hợp tác 0,8003s; chưa production latency acceptance |
| Có provider trả audio nghĩa là mọi voice/gender được hỗ trợ | gTTS vẫn chỉ nhận language, không thêm khả năng voice | Giữ nguyên limitation; không thay model/provider/engine |

Candidate local từ `647daeee444cc8dedf84f0d62e5fbc32d2eb74ab`; chưa
merge/deploy/live khi ghi. Case source và evidence:
`KIEM-THU/DANH-SACH-CASE.md` / `RT-TTS-START-DEADLINE-20261205`.

## Realtime session recovery: đối chiếu — 04/12/2026

Nguồn gốc: plan realtime30/11 trong Web#675 và contract context03/12:
“Provider choices, voice arguments, pricing/settlement and batch engines unchanged.”
Owner04/12 mở lại goal tự xử lý đúng lỗi realtime; không mở khóa các engine
sản phẩm đã hoàn thiện. Đối chiếu bằng source và test, không viết lại tài liệu gốc.

| Hợp đồng/hiện trạng | Candidate được phép thay đổi | Bằng chứng |
|---|---|---|
| Mỗi đoạn cold lặp cả cascade dù đoạn trước đã có audio | Riêng streaming chuẩn, cùng actor/session/resolvedvoice thử backend thành công gần nhất trước | Actual route RED2/4preservation → focused GREEN |
| Các provider/model/kwargs/timeout hiện có | Giữ nguyên; không gọi trùng candidate trong cùng đoạn | Outside-function comparator + attempt/custom regression |
| Custom Vault chỉ ba MiniMax; legacy JSON/WS không có affinity | Giữ nguyên, bypass cả adapter lẫn canonical helper | Safety/custom/no-scope/legacy tests |
| Cold callback, auth/HMAC/body/schema, ASR/dịch/ngữ cảnh/settlement | Giữ nguyên | Constructor-only text equality + protected AST/text + regression |
| Có audio/SRT nghĩa là toàn goal đạt | Không đúng: session đã4410 và chưa đo đủ quality/latency/controls | Web#675 acceptance ledger, candidate chưaLIVE |

Giới hạn vẫn giữ: gTTS không nhận lựa chọn voice/gender; affinity không sửa
khả năng đó. Cold warm-up có thể vẫn chậm. Không đổi giá/ví, không retry trả
phí để làm demo xanh. Candidate CHƯA deploy tại thời điểm ghi mục này.

## Realtime: phân biệt backend cuối và nguyên nhân fallback — 03/12/2026

Contract gốc không đổi: “Provider choices, voice arguments, pricing/settlement
and batch engines unchanged.” PR #1481 đã deploy, nhưng event backend cuối
không cho biết candidate trước bị timeout, thiếu cấu hình hay trả lỗi.

| Giả định cần đối chiếu | Bằng chứng hiện tại | Candidate này |
| --- | --- | --- |
| TTS khoảng 6 giây chắc là MiniMax | Ba nhãn canonical thực là gTTS; chưa có trace từng attempt | Chỉ đo outcome/thời gian của vòng lặp hiện hữu |
| Chọn giọng nam/nữ luôn tới fallback cuối | Hàm nguồn gọi gTTS chỉ với ngôn ngữ; giới tính giọng thật chưa đo | Ghi rõ thiếu hụt; không đổi provider/voice policy trong bản đo |
| Thêm log đã sửa latency hoặc giọng | Chín test chỉ kiểm quan sát và bất biến hành vi | Giữ các gate LIVE/quality/latency/voice chưa đạt |

Test trích đúng một hàm source và ba constants, không import toàn bộ Bot;
chỉ thay external primitives bằng fake. Tài liệu gốc và dòng sản phẩm khóa
không bị viết lại. Baseline RED7/2 pass; candidate9 pass; rollout vẫn riêng.

## Realtime TTS: đối chiếu khả năng quan sát backend — 03/12/2026

Nguồn gốc giữ nguyên: report realtime early-events01/12 và plan30/11 tại
Web#675; contract “Provider choices, voice arguments, pricing/settlement and
batch engines unchanged.” Không có yêu cầu thay provider trong batch này.

| Trước thay đổi / kỳ vọng | Bằng chứng hiện tại | Xử lý trong candidate |
| --- | --- | --- |
| Tổng `tts_ms` cho biết provider đã chạy | Timing chỉ cho tổng stage; canonical success tuple có prefix backend nhưng adapter bỏ qua detail | Thêm một INFO log hữu hạn, không đổi return value hoặc lựa chọn provider |
| Voice catalog provider là backend HTTP đã trả audio | `result.provider` vẫn là provider của resolved voice, không phải bằng chứng từng candidate trong cascade | Giữ result.provider nguyên trạng; nhãn canonical báo lại được ghi riêng |
| Thêm log sẽ sửa backpressure/latency | Holdout đã dừng pending4; unit log không tăng throughput hoặc chứng minh streaming | Giữ goal chưa đạt; logger chỉ mở phép đo, không nhận đã sửa lỗi |

12 case mới kiểm log/ẩn nhạy cảm và bất biến kết quả; tổng regression đo được
74 test+38 subtest. Không thay nguyên lý provider/engine đã khóa, không tạo job,
gọi provider hay mutate ví trong fixture. CI, runtime và kết quả live còn riêng.

## SubDub realtime context — đối chiếu03/12/2026

Nguồn gốc: `docs/reports/SUBDUB_REALTIME_EARLY_EVENTS_20261201.md`
và plan30/11 tại Web Issue675. Trích contract gốc: “Same authenticated
internal process-chunk route”; “Provider choices, voice arguments,
pricing/settlement and batch engines unchanged.”

| Contract gốc | Candidate context | Bằng chứng / giới hạn |
|---|---|---|
| JSON legacy và opt-in NDJSON đã ký | LegacyNone giữ eventshape; explicit context chỉ streaming translated modes | 29legacy+12new+17migrated=58test,38subtest |
| Cùng auth/actor/voice authority | Typed bounded context trong raw-body HMAC; guard trước ASR | Tamper và reconstruction tests; URL không đổi |
| Giữ provider/voice/batch/ví | Inject primitive vào adapter cũ, reuse canonical DeepL helpers | Protected source comparator; no real provider/DB |
| Câu dịch có context, không chờ TTS trước | Web truyền prior turns; Bot không tạo store/history authority thứ hai | ActualTCP5/HMAC5; latest3context/TTSoverlap |
| Đầu ra thật, nghĩa/latency/controls | Mock text/audio không chứng minh yêu cầu này | Original LIVE-A/B/C/D chưa đạt bản này |

Ghi chú01/12 “Web integration ... remain open” bên dưới là lịch sử:
pipeline đã có trên WebBASE37dddba7. Không diễn giải báo cáo cũ thành
runtime hiện tại. No-speechPR1478 đã khóa tại BotBASEbd17f16f; ứng viên
này giữ hành vi đó. Không dọn mã/dependency hay mở batch Multi/Smart.
Quyền push+PR chưa cho phép merge/deploy hoặc paid live.

## SubDub realtime — đối chiếu không có lời nói, 02/12/2026

| Yêu cầu/hành vi trước candidate | Bằng chứng hiện tại | Candidate và phần còn mở |
|---|---|---|
| Phiên tiếp tục qua khoảng không có lời nói rồi nhận lời tiếp theo | Một phiên NASA dừng ở 27,2 giây; canonical ASR ghi `deepgram_empty_transcript`, adapter giữ thất bại | Chỉ kết quả Deepgram có trạng thái/provider/chi tiết lành tính đúng hợp đồng trở thành đoạn rỗng hợp lệ; 17 ca offline đạt, còn chờ deploy/live |
| Lỗi ASR thật không được giả thành thành công | Test rỗng không rõ nguyên nhân, lỗi quyền/quota/mạng/provider và kết quả mâu thuẫn được giữ | Không bỏ lỗi, không retry trả phí, không tạo transcript/audio giả |
| Phụ đề, tiếng Việt, chất lượng, latency, controls/export và ổn định phải đạt trên nguồn thật | Lượt thật có 5 transcript, 5 bản dịch, 4 MP3 hợp lệ nhưng nguồn chưa chạy hết | Yêu cầu gốc tại Web Issue675 giữ nguyên; không đóng goal bằng bản sửa no-speech |

Tài liệu 01/12 bên dưới là mốc lịch sử. Web đã tích hợp early events;
Bot hiện vẫn có lỗi no-speech được đo ở bản `6ee5eda3`. Chi tiết tại
[báo cáo no-speech](../docs/reports/SUBDUB_REALTIME_NO_SPEECH_20261202.md).

## SubDub realtime — đối chiếu transport, 01/12/2026

| Contract trước candidate | Candidate opt-in | Phân loại |
|---|---|---|
| Process-chunk chờ ASR → dịch → TTS rồi trả JSON events | JSON mặc định giữ nguyên; chỉ body đã ký với `stream_events=true` nhận NDJSON sự kiện sớm và marker kết thúc | Chưa triển khai; không được gọi là đã hết trễ |
| Provider lỗi có thể để sự kiện rỗng trong JSON legacy | Streaming không phát marker thành công nếu adapter trả thất bại; lỗi không lộ upstream detail | Tách tương thích; không sửa auth hoặc pricing |
| Phụ đề/dịch tồn tại là đủ chứng minh live | Kế hoạch gốc yêu cầu tiếng Việt nghe được, chất lượng, latency, controls, export và stability | Yêu cầu gốc vẫn giữ, chưa nghiệm thu |

Nguồn đối chiếu và lệnh đo trong
[báo cáo early events](../docs/reports/SUBDUB_REALTIME_EARLY_EVENTS_20261201.md);
không thay tài liệu lịch sử thành lời khẳng định production.

## Đối chiếu UI bổ trợ — 11/10/2026

Các lỗi Back bỏ qua menu cha, mất origin Catalog/Tài khoản và kiểm tra ID
Ticket được đối chiếu riêng trong
[Telegram UI handover](../docs/reports/TELEGRAM_UI_BATCH_HANDOVER_20261011.md).
Bảng phân biệt hành vi cũ và candidate ở đó là nguồn cho batch UI đang kiểm
chứng; các đối chiếu engine/sản phẩm trong tài liệu này giữ phạm vi/ngày gốc.

## Tài liệu giai đoạn trước

Nguồn đối chiếu:

1. `docs/superpowers/specs/2026-08-20-product-video-real-output-design.md`
2. `docs/reports/TOAN_AAS_2H_SYSTEM_AUDIT_20260616.md`
3. `docs/architecture/TOAN_AAS_GATE_CALLBACK_STATE_MAP_20260616.md`

## Đối chiếu

### Delta callback/UI đã kiểm chứng — 15/10/2026

Chức năng UI nhỏ vẫn giữ cùng callback registrations và Back/Home contracts;
candidate chỉ chặn payload số malformed/out-of-range trước lớp đọc dữ liệu:

| Surface | Hiện tại trong candidate | Không thay đổi |
|---|---|---|
| Ticket Admin/customer | ID/offset ngoài SQLite int64 nhận một alert trước lookup | ownership, status, action, pending và Back |
| Internal Archive | `view`/`file` ID lỗi nhận một alert trước document lookup | storage, file delivery, stale recovery và Back |
| Knowledge Vault | `use`/`approve_prompt`/`approve_asset` ID lỗi nhận một alert trước Vault | prompt/asset content, import và approval branch hợp lệ |
| Document Tools | `docflow|confirm` ACK sau admission nội bộ và trước language lookup/render | xử lý file, delivery, charging và pending business logic |

Evidence cục bộ là fixture registered-handler, không phải production/live claim;
`origin/main` và candidate SHA/CI/runtime phải được đối chiếu riêng trước merge.

| Chức năng gốc | Hiện tại | Trạng thái |
|---|---|---|
| Video AI Prompt -> Add-on -> tier -> invoice -> confirm -> job | Tail hiện khóa 6 màn Add-on, Review, Quality, Invoice, Confirm, Status | Còn dùng, đã mở rộng |
| Video AI Prompt và Ảnh là hai lane riêng | Public product giữ `video_ai_real`; executor tách `video_ai_prompt` / `video_ai_image` | Còn dùng |
| Add-on giữ theo draft và materialize sau render | Tail/session giữ content, asset, add-on và owner snapshot | Còn dùng |
| Tier Video AI cũ tập trung 300/400 | Video AI Chân thật hiện có 10 tier: 200..1500 theo catalog | Tài liệu cũ không còn đủ |
| Frame dùng renderer riêng | Frame vẫn có 3 quality và pricing/engine riêng | Còn dùng, không được fallback Video AI |
| Long video public guard cũ | `multi_scene_film` có planner/Tail riêng; live output vẫn cần matrix mới | Dùng khác, live pending |

## Chỗ tài liệu cũ không còn đúng

- `docs/reports/TOAN_AAS_2H_SYSTEM_AUDIT_20260616.md:30,40` mô tả chủ yếu tier `300/400`; source hiện có 10 tier công khai cho Video AI Chân thật.
- `tests/test_p0_video_tail_confirm_logo_idea_backstack.py:56` đòi Logo/Summary trước Quality; Owner contract hiện tại là Add-on -> Review -> Quality -> Invoice -> Confirm -> Status.
- `docs/architecture/TOAN_AAS_GATE_CALLBACK_STATE_MAP_20260616.md:33` ghi `longvideo|start` planning-only; route hiện tại của `multi_scene_film` thuộc UIFLOW3/Tail và live output vẫn pending.
- Một số test cũ so tier theo thứ tự số; catalog hiện sắp theo giá/copy, vì vậy contract đúng là đủ đúng tập tier và đúng identity.

## Không có trong tài liệu cũ

- Lane tự nhập phải đi thẳng Tail sau khi provider-free planner dựng đủ cảnh.
- Asset gate fail-closed cho Frame/Storyboard/Self-shot và Video AI Ảnh.
- Service guard từ chối forged/unsupported tier trước state mutation.
- Durable parent snapshot để Back đúng owner sau bot restart.
- Full live matrix 9 lane + 10 tier với artifact/receipt/0 Xu.

## Rác hoặc bất nhất đã thấy

- 11 assertion baseline trong 2 test contract cũ đã fail y hệt trên `origin/main cd4acb8`; chưa sửa trong task này để tránh lan man.
- GitHub CLI local có token hết hiệu lực; chưa tạo label/Issue/Project thật. Tracker trong branch đang là nguồn tiến độ có thể đọc trên GitHub.

## Đối chiếu Public Landing — Motion 26/08/2026

Nguồn ban đầu đã tìm thấy: `index.html` tại base `5a4f942bc0b2e8820a96c5772ddb6372f1648604`; mẫu AI Suite Home/Login và NGOCTINCO chỉ là nguồn kỹ thuật chuyển động, không phải nguồn nội dung.

| Chức năng ban đầu | Hiện tại | Trạng thái |
|---|---|---|
| Hero giới thiệu và CTA Workspace/Telegram | Giữ nguyên URL/copy; semantic content luôn opacity `1`, chỉ settle `8px/360ms` một lần | ✅ Còn dùng |
| Các section nội dung hiện mặc định | Vẫn fail-open; chỉ section dưới fold nhận pending | ✅ Còn dùng |
| Form gửi JSON tới `/lead` | Không đổi endpoint, payload hoặc source authority | ✅ Còn dùng |
| Tablet/mobile/reduced-motion | Nội dung hiện ngay, không presentation motion | ✅ Đã khóa bằng test |
| Landing tĩnh không có parallax | Thêm parallax riêng `.workflow-preview`, desktop-only, tối đa `10px` | ⚠️ Mở rộng presentation |

Chỗ tài liệu cũ không còn đúng: dòng nói GitHub CLI hết hiệu lực đã lỗi thời; ngày 26/08/2026 `gh auth status` xác nhận tài khoản đăng nhập, issue Tester Landing là `#884`. Tài khoản hiện thiếu scope `read:project`, nên chưa gắn issue vào GitHub Projects; tracker issue vẫn là phiên Tester có ID/link.

## Đối chiếu SubDub tự động 2 giọng — 27/08/2026

Nguồn thiết kế trước: `docs/superpowers/plans/2026-08-14-subdub-per-speaker-auto-gender-cast.md`.

| Chức năng gốc | Hiện tại | Trạng thái |
|---|---|---|
| ASR Deepgram tạo cue và speaker label | Auto lane bắt buộc request diarization có speaker fields; fail-closed trước TTS nếu thiếu | ✅ Còn dùng |
| Deepgram model dùng chung từ `AgentDeepgram.REQUEST_PARAMS` | Default/manual giữ `nova-2`; auto diarized override call-scoped thành `nova-3-general` | ⚠️ Tách theo năng lực |
| Auto 2 giọng và multi dùng chung cast contract | Exact-two dùng local UVR + PANNs ONNX trên stereo PCM và tự vote từng speaker; raw-frame fallback bị loại; multi module vẫn byte-locked trên owner riêng | ⚠️ Cô lập exact-two, multi chưa LIVE PASS |
| Admin không trừ Xu | Receipt vẫn phải hiển thị đủ giá niêm yết; settlement admin `charged_xu=0` | ✅ Còn dùng |
| Âm lượng chọn bằng các nút phần trăm cố định | PR #896 thêm `10` preset là regression; hiện dùng hai layer cùng một hàng và nhập số gốc `0–100`, lồng `0–200` | ❌ Bỏ preset, giữ numeric |
| Mỗi kiểu giọng có bảng âm thanh riêng | Cả `2` lane và `6` kiểu giọng dùng chung một audio owner; test ma trận `12` case | ⚠️ Tài liệu cũ không còn đúng |
| TTS nối tiếp có thể đẩy cue sau và kéo dài video để giữ hết câu dịch | Exact 2-speaker đo đơn vị nói của câu gốc/câu dịch trên timestamp ASR, yêu cầu provider speed tối đa `1.8x`, đo duration TTS thật rồi `atempo`/pad riêng từng cue; start/end cue và duration nguồn bất biến | ❌ Bỏ drift tích lũy |
| Combo Auto tự gửi thêm SRT sau MP4 | SRT vẫn là artifact gắn phụ đề/QC và tải chủ động; success path chỉ tự gửi MP4 rồi receipt | ❌ Bỏ file delivery dư |

Chỗ tài liệu/code cũ không còn đúng: request diarization trước live job
`#EE4E7E69CD` kế thừa `model=nova-2`. Fixture Mandarin hai người có audio đo
được nhưng provider trả empty transcript. Source hiện override duy nhất
`bot.py:subdub_deepgram_request_params(require_diarization=True)` sang
`nova-3-general`; default route không đổi. LIVE output vẫn pending cho tới khi
có MP4 Telegram thật.

Chỗ UI cũ không còn đúng: ảnh/bảng preset `Gốc 20–100%` và `Lồng 80–200%` là
code thêm tại PR #896, không phải baseline được Owner khóa. Bằng chứng Git cho
thấy pre-#896 đã có callback nhập số; production rollback hiện chỉ xóa `32`
dòng preset/action và đổi `public_fixed_percentage_grid=True → False`. Các
numeric callback, pending state, mux, pricing, wallet và engine không đổi.

GitHub tester cloud readback ngày 28/08/2026: `gh label list --limit 60` trả đúng
`21` labels: `5` trạng thái, `4` mức độ, `3` loại và `9` mặc định; `gh issue
list --limit 10 --state all` trả 2 issues (`#884`, `#81`). Repo có 4 issue
templates tách Product Video/SubDub; chưa tạo SubDub issue mới trong correction
này. Case local dưới `KIEM-THU/` là nguồn chuẩn. `gh project list` chưa đọc được
vì token thiếu `read:project`; không tự chạy `gh auth refresh` và chưa tuyên bố có
Projects board khi chưa có readback.

## Đối chiếu Product Video provider/giá — 27/08/2026

Nguồn mới đã đối chiếu:

1. `config/product_video_price_route_map_20260827.json`
2. `docs/knowledge/PRODUCT_VIDEO_PRICE_ROUTE_MAP_20260827.md`
3. `https://api.shopaikey.com/pricing`
4. `https://key4u.vn/api/pricing_v3`
5. `https://api.key4u.vn/v1/models`

| Chức năng/tài liệu cũ | Hiện tại | Trạng thái |
|---|---|---|
| Key4U base `api.key4u.shop` | Dùng `api.key4u.vn`; `.shop` không còn là endpoint vận hành | Không còn đúng |
| Một generic JSON contract cho mọi video family | VEO dùng multipart; Kling và Hailuo dùng JSON/poll family riêng | Không còn đúng |
| Kling v3 đọc như giá mỗi lần tạo | Giá live tính theo giây; chi phí phải nhân đúng thời lượng cảnh | Không còn đúng |
| Tier 400 ưu tiên Key4U VEO | ShopAIKey VEO Fast `4.550 VND/2 cảnh` đứng trước Key4U `21.151 VND/2 cảnh` | Đã đổi route |
| Tier 800 có ShopAIKey Grok fallback | Chưa đủ artifact audio/pro-motion 10 giây nên không đủ điều kiện route | Bị loại khỏi route |
| Snapshot provider 11/08 quyết định runtime | Chỉ giữ làm lịch sử dựng giá khách; file map 27/08 quyết định runtime | Không còn đúng |

Giá khách hiện hành vẫn là `80`, `110`, `160`, `200`, `220`, `220`, `370`, `370`, `1.260`, `2.360` Xu/cảnh. Không được suy lại giá khách từ chi phí provider mới; mọi đổi giá hoặc thứ tự route phải sửa file map trước, có URL/timestamp bằng chứng rồi chạy comparator. LIVE vẫn pending cho tới khi từng lane/tier giao MP4 thật 2 cảnh có audio, add-on, receipt và `0 Xu`.

## Đối chiếu `NOT_START` và durable fallback — 27/08/2026

| Chức năng/tài liệu cũ | Hiện tại | Trạng thái |
|---|---|---|
| Không có final path thì báo renderer unavailable | Provider task còn `NOT_START` phải giữ pending/poll với nguyên nhân thật | Không còn đúng |
| `automatic_fallback_allowed=false` chặn mọi đường fallback | Vẫn chặn fallback ngầm; final confirm + exact quote + primary task thật được một Key4U fallback idempotent cho mỗi scene | Đã làm rõ |
| Worker claim/recovery có thể dùng generic retry count | Existing provider task chỉ poll; controlled fallback có khóa riêng; không resubmit primary và không chạm wallet | Đã khóa bằng test |

Bằng chứng là PV-L01 job `22`: hai ShopAIKey task thật, `0/2` clip, terminal `provider_not_start`, `charged_xu=0`. Source correction có focused `6 passed`, protected `51 passed`, `NEW_FAILURES=0`; LIVE output vẫn pending.

Live job `23` bổ sung một bất nhất mới: route snapshot ghi provider chain đầy đủ, worker readiness cũng có ShopAIKey + Key4U, nhưng trường job-level `provider_order` chỉ còn ShopAIKey nên fallback list rỗng. Hiện tại policy phục hồi duy nhất Key4U từ readiness/capability cục bộ sau khi primary task đã stall và mọi gate xác nhận/quote/idempotency đạt; missing confirm hoặc quote lệch vẫn bị test chặn.

## Đối chiếu SubDub failure loop sau PR #904

| Chức năng gốc | Hiện tại | Trạng thái |
|---|---|---|
| Deepgram là nguồn duy nhất cho transcript + diarization Auto | Deepgram vẫn chạy trước; exact 2-speaker mới có fallback Key4U Whisper cue + Gemini Transcribe diarization khi Deepgram trả empty | ⚠️ Mở rộng có điều kiện |
| Key4U ASR dùng `api.key4u.shop/v1` | Runtime canonical dùng `api.key4u.vn/v1`; `.shop` lỗi TLS certificate và không được bypass verify | ⚠️ Tài liệu hostname cũ sai |
| Auto multi và Auto 2 giọng dùng cùng request diarization | Multi vẫn Deepgram-only và byte-locked; fallback mới không được forward khi `auto_speaker_lane=multi` | ✅ Cô lập theo Owner |
| Speaker labels đến từ provider, classifier chỉ đọc acoustic evidence theo label | Key4U cung cấp `18` cue timestamp; Gemini cung cấp `125` timed speaker words; mapping thời gian tạo đúng `2` labels trước classifier | ✅ Giữ nguyên trách nhiệm |

Chỗ tài liệu cũ không còn đúng: dòng khẳng định Deepgram là provider duy nhất
không còn đủ cho lane 2. Bằng chứng fixture hiện tại cho thấy Deepgram HTTP `200`
nhưng transcript/word/speaker đều `0`, trong khi Gemini Transcribe trả đúng `2`
speaker và `125` timed annotations. Đây không mở fallback cho multi/default/manual
và không thay classifier/cast/audio/pricing/wallet.

Bẫy đã khóa sau review: chỉ chấp nhận Key4U segments có `provider_timestamps=true`
và đầy đủ timestamp thật; fallback luôn ghim riêng `https://api.key4u.vn/v1`;
parser Gemini chỉ đọc `steps[].content[].annotations[]` có `type=word_info`;
video dài phải chunk (>5 phút ở Auto) dừng `AUTO_CAST_UNAVAILABLE` trước mọi
Key4U/Gemini fallback call.

### Đối chiếu retry Key4U transcript — 28/08/2026

| Chức năng cũ | Hiện tại | Trạng thái |
|---|---|---|
| Key4U fallback gọi đúng một lần rồi fail manual | Exact 2-speaker confirmed job được tối đa 2 attempts khi lần đầu empty/retryable | ⚠️ Sửa theo live evidence |
| Mọi lỗi Key4U đều có thể retry | HTTP 401 và response có segment nhưng thiếu timestamp provider dừng ngay | ✅ Fail-closed |
| Retry có thể áp cho multi/default/manual | Chỉ cờ exact two-speaker fallback mới vào owner này; multi/default/manual giữ zero fallback | ✅ Cô lập |

Chỗ tài liệu cũ không còn đúng: one-shot Key4U không đủ trước transient response
đã đo trên job `#00911B6FF0`. Diagnostic ngay sau đó chứng minh cùng
`whisper-1 verbose_json` trả `18` timed segments; do đó bounded retry nằm
trong fallback boundary, không phải thay classifier hoặc ép speaker.

Chỗ transport cũ cũng không còn đúng: multipart `data=list[tuple]` tạo sync
request stream và bị `httpx.AsyncClient` từ chối trước HTTP. Hiện form dùng
`dict`, giữ nguyên các field `model/response_format/
timestamp_granularities[]/language`; regression test dùng real MockTransport,
không giả adapter.

Live job `24` cho thấy connector policy đúng vẫn chưa đủ nếu server claim gate terminal hóa trước worker. Hiện claim transaction tính controlled-fallback eligibility trước ledger terminal decision và chỉ miễn đúng fallback Key4U đã xác nhận; `automatic_resubmit_allowed=false` vẫn chặn submit lại primary. Job/artifact/receipt LIVE vẫn pending.

### Đối chiếu acoustic cast karaoke sau job `#6DC569C0A6`

| Chức năng/tài liệu cũ | Hiện tại | Trạng thái |
|---|---|---|
| Hai speaker labels đồng nghĩa classifier đủ evidence | Job có `18` cue, đúng `2` labels nhưng raw full-mix whole-window pitch vẫn manual-required do backing music | ❌ Không còn đủ để PASS |
| Engine hai giọng phải byte-for-byte PR #842 mãi mãi | Raw-frame fallback đã bị review bác và xóa; exact-two dùng local UVR + PANNs ONNX trên stereo PCM, còn shared pitch/multi owner giữ nguyên | ⚠️ Authority exact-two được thay bằng evidence thật |
| Filter giọng #853 giúp nhận diện nam/nữ | Comparator trên fixture thật trả `high/high`; filter bị cấm ở lane 2 và chỉ còn là owner riêng của multi | ❌ Sai trên fixture acceptance |
| Nam/nữ được suy ra bằng cách ép hai label thành hai giới | Mỗi label tự vote male/female rồi map `male=low`, `female=high`; male/male, male/female, female/female đều được test; tie/weak fail-closed | ✅ Không forced pairing |

Chỗ tài liệu gốc không còn đúng: câu “exact Git blob PR #842 là toàn bộ engine
hiện tại” không còn đúng cho authority exact-two. Source correction gọi service
UVR + PANNs ONNX chỉ khi đúng lane hai speaker; không đổi
`subdub_speaker_cast.py`, `auto_multi_speaker.py`, PCM filter, provider,
pricing hay wallet.

### Đối chiếu sau Auto 2-speaker LIVE PASS — 28/08/2026

| Chức năng/tài liệu cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| MP4 đã giao một lần nghĩa là lane hai giọng đã xong | Chỉ khóa sau combo job `#3A3BEA618D` và standalone `#282347E26C` cùng giao MP4 thật + receipt, không file phụ, trên runtime `e819c1cd...` | ✅ Hai lane LIVE PASS |
| Ghép TTS nối tiếp để không mất chữ dịch | Mỗi cue đo source/target speech rate, provider speed tối đa `1.8x`, fit bằng `atempo`/pad trong chính cue; boundary và final duration nguồn bất biến | ❌ Cơ chế nối tiếp cũ bị bỏ |
| Combo Auto phải gửi thêm SRT | SRT `18` cue là artifact nội bộ/QC hoặc tải chủ động; automatic delivery là MP4 → receipt | ❌ File tự động dư bị bỏ |
| Có hai speaker thì buộc một nam, một nữ | Mỗi speaker vote độc lập; fixture live ra male/low `7/8` và female/high `8/10`, nhưng male–male/female–female vẫn hợp lệ nếu evidence đạt | ❌ Không forced pairing |
| Admin `0 Xu` nên dubbing price có thể bằng `0` | Combo vẫn niêm yết subtitle `61`, dubbing `75`, total `136`; standalone dubbing/total `77`; chỉ settlement là `charged_xu=0` | ❌ Không còn giá lồng tiếng giả 0 |
| Back/status và create-voice có thể tái dùng copy generic | Hai callback đúng nhưng nhãn live sai; PR `#922` đổi đúng `2` dòng, `5` UI/audio tests; deploy/runtime `2fd989e...` đã readback | ✅ Đã khóa runtime |

GitHub tester surface đo ngày 28/08/2026 vẫn có `21` labels, issue `#884` và
`#81`, `2` template SubDub, `3` case `SD-2S-01/SD-2S-02/SD-MS-01`; Projects
chưa đọc được vì token thiếu `read:project`. Không tự chạy `gh auth refresh`.

### Đối chiếu Auto multi-speaker source — 29/08/2026

| Chức năng/tài liệu cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| Auto multi không dùng cue-lock của Auto 2 | Marker multi dùng cùng speech-rate/per-cue fit/source-duration owner; manual/default vẫn không bật | ⚠️ Source PASS, chờ live |
| Combo multi tự gửi MP4 rồi SRT | Cả combo và standalone multi success chỉ tự gửi MP4 rồi receipt; SRT internal/explicit download | ⚠️ Source PASS, chờ live |
| Hai provider label đủ đại diện nhiều người nói | Acceptance fixture refined có `36` cue, đúng `3` label; sidecar `2` label bị loại underclustered | ❌ Tài liệu cũ không đủ |
| Một test English đủ chứng minh nhiều ngôn ngữ | Adapter giữ target/translate marker cho `vi`, `ja`, `en`, `ko`, `zh`; live representative vẫn chạy English | ⚠️ Mở rộng source contract |
| Multi có thể sửa classifier/cast lane 2 để dùng chung | Exact-two files/hashes giữ nguyên; multi chỉ dùng shared timing/delivery seam | ✅ Lane 2 vẫn khóa |

Source evidence: final focused `23 passed`; protected effective `82 passed` +
đúng `3` baseline failures, `NEW_FAILURES=0`; provider/wallet mutation `0`.
Chưa có deployed multi MP4 thì không được ghi `LIVE PASS`.

#### Đối chiếu failure live `#7C4BE502C0`

| Chức năng/tài liệu cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| Deepgram PASS nghĩa là diarization đủ cho Auto multi | Deepgram `listen/PASS` tạo sidecar `32` cue nhưng chỉ `2` label; multi terminal `AUTO_CAST_MANUAL_REQUIRED`, `0 Xu`, chưa TTS/mux/artifact | ❌ HTTP/provider PASS không phải multi PASS |
| Có thể tách label thiếu bằng cao độ | Pitch/register chỉ là thuộc tính giọng, không phải identity; cách này có thể bịa người khi một người đổi pitch hoặc có nhạc nền | ❌ Bị loại sau independent review |
| Fallback Key4U+Gemini chỉ tồn tại cho exact 2-speaker | Exact fallback vẫn khóa nguyên byte; multi có adapter re-diarization riêng sau final-confirm, không truyền speaker count và chỉ nhận `3–8` label | ⚠️ Mở rộng cô lập |
| Provider lặp word annotation không ảnh hưởng | Mọi word identity được canonicalize/dedup; conflict speaker trên cùng word/timestamp làm fail-closed trước overlap mapping | ✅ Cổng identity mới |
| Multi cast cần classifier pitch riêng | Multi tái dùng UVR+PANNs authority đã ship qua adapter `3–16` label, chung lock/budget nhưng không sửa exact-two files | ✅ Tái sử dụng engine khóa |
| Audio provider preprocessing có thể làm đồng bộ trên event loop | PCM streaming chunk `1 MiB`, conversion + JSON worker thread, một admission lock; concurrent job fail trước allocation/call | ❌ Cơ chế cũ không an toàn tải |

Bằng chứng hiện tại: protected matrix `135 passed + 14 subtests`; exact provider
baseline/branch cùng `49 passed`, `NEW_FAILURES=0`; changed-file compile/diff exit
`0`; review độc lập Critical `0`, Important `0`. Merge/deploy/runtime/combo MP4/
standalone MP4 vẫn là các cổng riêng.

#### Đối chiếu failure live `#22B138532B` — 30/08/2026

| Chức năng/tài liệu cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| File ID mới tự động tạo toàn bộ phiên Auto mới | Fresh file identity đã đổi nhưng `5` field private `auto_exact_*` vẫn sống trong pending dict | ❌ Tài liệu cũ sai |
| Có `auto_exact_resume=true` luôn nghĩa là genuine resume | Chỉ đúng khi tiếp tục cùng nguồn; upload nguồn mới phải xóa resume authority trước khi merge fields | ⚠️ Đã sửa source boundary |
| Receipt cũ hoặc provider PASS đủ để bỏ qua re-diarization | Job mới Deepgram PASS/`32` cue nhưng chỉ `2` label; vẫn phải chứng minh `3–8` label cho multi | ❌ Không phải multi PASS |
| Có thể xóa toàn bộ voice state khi đổi nguồn | Correction chỉ xóa `5` private fields; giữ `auto_speaker_lane=multi`, voice mode và âm gốc/lồng `40/150` | ✅ Phạm vi tối thiểu |
| Fix boundary có thể thay đổi resume thật | Comparator genuine resume vẫn không gọi re-diarization; `3` focused tests PASS | ✅ Resume thật được bảo vệ |

Bằng chứng correction: RED `1 failed in 5.60s`; focused GREEN `1 passed in
520.48s`; multi protected `53 passed`; exact-two/audio `82 passed`; exact-two
hashes `2/2` nguyên vẹn; branch/baseline cùng đúng `3` failure ID nên
`NEW_FAILURES=0`; compile/YAML/diff/scope/secret exit `0`; provider/wallet `0`.
Tester surface local có `4` templates và `3` SubDub cases. Docs/Strategy V2 có
`8 passed` + đúng `1` baseline fixture-hash failure tái hiện trên clean HEAD.
Chưa deploy và chưa có MP4 mới nên trạng thái vẫn là source-local ready.

#### Đối chiếu failure live `#DB4FFFD7F6` — 30/08/2026

| Chức năng/tài liệu cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| `AUTO_CAST_MANUAL_REQUIRED` nghĩa là direct multi provider chưa được gọi | Durable job/manifest cũ làm rơi attempted/provider/status/http/detail/counts; direct outcome của job `#DB4FFFD7F6` vì thế là `UNKNOWN` | ❌ Không được suy từ field thiếu |
| Telegram progress timeout là root failure | Journal chỉ có best-effort progress warning; terminal authority là cast manual-required sau sidecar `32` cue/`2` label | ❌ UI warning không phải root |
| Terminal generic đủ để điều tra provider | Correction giữ đúng `8` field bounded ở manifest + durable terminal và loại `api_key`, raw response, credentials/provider payload | ⚠️ Source diagnostics ready |
| Có diagnostics mới nghĩa là output đã được sửa | Provider request/retry/mapping/TTS/mux không đổi; combo vẫn chưa có MP4 và standalone chưa được chạy | ❌ Chỉ là evidence seam |
| Có thể dùng lại lệnh live cũ để rerun | Authorization tạo job `#DB4FFFD7F6` đã được dùng; job mới cần Owner action-time confirmation mới sau deploy | ✅ Chốt side effect |

Evidence live: runtime `aaf3a9c6...`, fixture `9,869,032` bytes/SHA
`83DE97B...`, Confirm `1`, engine jobs `319 -> 320`, duplicate `0`, TTS/mux/
artifact/delivery `0`, transactions/provider-usage `0/0`, credit events `11`,
wallet `200/0`. Sidecar `5,425` bytes/SHA `08D5CC60...` có `32` cue và `2`
label. Evidence source hiện tại: RED `2 failed in 7.43s`; functional durable
GREEN `2 passed in 9.46s`; direct adapter `3 passed in 7.10s`; exact provider
detail RED `1 failed in 7.19s` -> GREEN `2 passed in 5.85s`; hai file focused
conditional manifest RED `1 passed + 1 failed in 6.55s` -> GREEN `2 passed in
562.59s`; cuối `58 passed in 6.87s`; exact-two/audio `86 passed in 8.92s`; Task7
branch/clean cùng đúng `6 passed + 7` failure IDs, `NEW_FAILURES=0`; compile
exit `0`; source provider calls/wallet mutations `0/0`. Multi vẫn chưa LIVE PASS.

## Đối chiếu Product Video flow/artifact sau job 25 — 28/08/2026

| Chức năng/tài liệu cũ | Hiện tại | Trạng thái |
|---|---|---|
| Canvas `9:16` đồng nghĩa hình thật phủ kín dọc | Job `25` có stream `540x960` nhưng nội dung ngang bị pad đen, hình co nhỏ | Không còn đủ để PASS |
| Add-on bật trong UI sẽ tự tới renderer | Job `25` có `subtitle_requested=1` và SRT nhưng legacy plan làm manifest rơi subtitle | Không còn đúng |
| Callback ACK là bước bắt buộc trước logic | Telegram timeout/502 làm 10 tier và Confirm đứng nguyên màn | Đã sửa thành best-effort |
| Ý tưởng video có executor `video_idea_to_product` độc lập | Executor phải alias về owner `video_idea` để tạo Invoice/Confirm/Status Tail | Đã khóa contract |
| Kho trend chỉ có Google Trends và TikTok reference | Backend có bốn nhóm public metadata Media/Facebook/YouTube/TikTok, refresh 7 ngày | Đã mở rộng không đổi UI |
| Trend chọn tỉ lệ rồi đi thẳng sang nhân vật | Cả `4` lane Trend phải qua content source, profile/preset, content choice và Preview trước entity flow | Flow cũ đã phục hồi |
| Telegram document có thể luôn dùng `get_file/download_to_drive` | Local Bot API có file path/transport riêng; Trend phải dùng shared bounded byte downloader như các Video lane ổn định | Direct path gây `InvalidToken`, đã sửa source |

Bằng chứng hiện tại: job `25` đã delivery message `27576` và `0 Xu`, nhưng PV-L01 vẫn FAIL do letterbox + subtitle drop. Source correction có focused `45 passed`, quality/manual `39 passed`, Trend/scene `52 passed`, full output `24 passed`, compile `0`; UI lock `14/14` function bytes. Phải rerun live exact case sau deploy mới được đổi trạng thái thành PASS.

Bằng chứng phục hồi Trend ngày 29/08/2026: exact RED `4 failed, 1 passed` ->
GREEN `5 passed`; `5` selector hợp đồng lịch sử và `3` transition runtime đưa
file restore lên `8 passed`. So sánh bảy file là
branch `119 passed + 2` failure Script baseline và clean main `117 passed + 3`;
`NEW_FAILURES=0`. Tail/quality/UI protected `59 passed`. PR #928 đã deploy exact
runtime `fe25cc05...` qua run `33237168072`; bot + owner worker cùng SHA và
heartbeat generation mới hợp lệ. Chưa có artifact full-flow mới nên Trend vẫn
chưa được đánh dấu LIVE PASS.
Post-rebase exact main `da817b65...`: `186 passed + 2` failure Script baseline;
compile exit `0`. Artifact thật vẫn là cổng riêng.

## Đối chiếu Tail chọn chất lượng — 28/08/2026

| Chức năng/tài liệu cũ | Hiện tại | Trạng thái |
|---|---|---|
| Callback chất lượng có thể clamp số bất kỳ về `200..1500` | Chỉ nhận exact tier có trong catalog hiện hành của đúng product; callback giả/stale fail-closed | Không còn đúng |
| Snapshot kế hoạch trước Tail luôn đủ cho RouteEngine | Chọn tier có thời lượng khác cần execution snapshot mới, hash mới và cùng một authority cho RouteEngine/storyboard/invoice/guard | Đã sửa |
| Product ngoài AI Real luôn dùng duration mặc định planning | Planning UI vẫn giữ mặc định; execution snapshot và session dùng duration của tier đã chọn | Đã làm rõ |
| Canonical Storyboard owner là `video_storyboard` | Public/UI/Tail dùng `storyboard_prompt`; RouteEngine giữ alias cũ và nhận thêm canonical alias | Tài liệu tên cũ không còn đủ |
| Hiện lại danh mục sau exception nghĩa là tier rẻ nhảy sang tier đắt | Live log chứng minh callback vẫn là `select|400`; catalog chỉ là recovery screen, chưa có Invoice/job/provider/wallet mutation | Cách đọc cũ sai |

Bằng chứng source: `130 passed` acceptance, `25 passed` RouteEngine, `17 passed`
quality matrix, `14/14` UI hashes, `NEW_FAILURES=0`, compile/diff exit `0`.
Merge/deploy/runtime và live traversal vẫn là các cổng riêng.

## Đối chiếu Strategy V2 và báo cáo sau delivery — 28/08/2026

| Tài liệu/cách làm cũ | Strategy V2 hiện tại | Trạng thái |
|---|---|---|
| Live mọi lane, lấy manual lane ngắn làm mẫu | Chỉ live 1 lane phức tạp nhất mỗi product; manual/direct-input là source-contract coverage | Không còn đúng |
| Video AI Chân thật chạy riêng đủ 10 tier, mỗi tier 2 cảnh | Tier `400` được 8 representative rows bao phủ; 9 tier còn lại phân cho product tương thích và dùng 1 cảnh | Không còn đúng |
| Video tự quay là 1 product | Có 2 product/engine độc lập: đổi cảnh và biến đổi điện ảnh; cả hai có representative row | Không còn đúng |
| Video dài tập và Chỉnh sửa Video nằm trong matrix hiện tại | Long Video bị loại; Local Edit đã khóa; AI Edit hoãn cùng Long Video | Không còn đúng |
| MP4 Telegram là terminal customer outcome duy nhất | Sau MP4 receipt + settlement còn đúng 1 business report, có message-id durable và dedupe | Đã mở rộng |
| Add-on state có thể rebuild từ profile defaults | Strict `product-video-addons-v1` từ Tail phải giữ nguyên tới worker; profile không được tự bật voice/music/subtitle | Không còn đúng |

Số đo hiện tại: 8 representative rows, 9 quality-only rows, 17 final jobs,
28 scene renders, 4 source-image tasks và tối đa 32 external create calls. Nguồn
đối chiếu là `KIEM-THU/product-video-live-strategy-v2.json`; case tester phải lấy
từ `KIEM-THU/DANH-SACH-CASE.md`, không lấy từ ma trận PV-L01..PV-L09 lịch sử.

Chỗ tài liệu gốc không còn đúng quan trọng nhất: một lane đã LIVE PASS phải khóa
route/test/artifact; sản phẩm sau chỉ nối adapter vào engine đã chứng minh. Không
được sửa product đã PASS để làm product mới chạy. `merged != deployed != LIVE`, và
MP4 hợp lệ vẫn chưa đủ nếu Add-on truth, report receipt hoặc zero-wallet evidence
còn thiếu.

## Đối chiếu PV2-R01 job #28 và provider authority theo cảnh - 29/08/2026

| Chức năng/tài liệu cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| Root `provider_task_ids/provider_status` đủ đại diện job nhiều cảnh | Job `28` root chỉ đếm `1` task và mất authority, nhưng `scene_tasks` + hai map durable giữ đúng `2` task, một cho mỗi cảnh, cùng authority `IN_PROGRESS` | Không còn đúng |
| `failed_no_charge` luôn thắng mọi provider snapshot | Chỉ explicit exhaustion/cancellation/delivery thắng; marker failed stale được scene task đang chạy sửa về polling khi root vẫn yêu cầu pending | Đã làm rõ fail-closed |
| Worker hết generic retry thì cần submit job mới | Claim boundary CAS-requeue chính job cũ với `recovery_existing_tasks_only`; submit/resubmit/fallback đều bị ép false | Không còn đúng |
| Provider nhận task hoặc HTTP 200 là video PASS | Hai task job `28` được nhận và pollable nhưng chưa có scene artifact/final MP4/receipt, nên vẫn LIVE RED | Không còn đủ để PASS |

Bằng chứng production: runtime `42cbf929...`, request `VID-20260829-D78AA3`,
project/job/outbox `32/28/27`, `attempts=5/max=3`, hai scene authority
`IN_PROGRESS`, outbox `terminal_failed`, delivery attempts `0`, charged Xu `0`.
Source correction có focused/recovery `7 passed`, protected `68 passed + 5` exact baseline
deselected, broad impact branch/clean cùng đúng `34` historical failures,
`NEW_FAILURES=0`; compile/diff/docs/state/secret sạch. Recovery preflight RED
chứng minh claim scan từng có thể hồi sinh job #27 explicit exhaustion; shared
terminal-reason guard hiện giữ #27 terminal, giữ #28 poll-only, và `4` selector
recovery hiện hữu PASS mà không thêm provider submit route.

Chỗ tài liệu cũ không còn đúng cần nhớ: một summary root có thể là dữ liệu trình
bày đã collapsed, không phải authority cho multiscene. Trước khi terminal hóa phải
đọc task identity, actual status source và clip validity của từng scene; ngược lại,
không được dùng scene status cũ để hồi sinh job đã cancelled, delivered hoặc có
terminal reason explicit. `PV2-R01` chưa LIVE PASS cho tới khi chính hai task cũ
được materialize thành MP4/receipt/report đạt đủ acceptance.

## Đối chiếu recovery budget và authority repair - 30/08/2026

| Chức năng/tài liệu cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| Hết `3` recovery luôn đồng nghĩa provider task đã hết hiệu lực | Job #28 dùng đủ `3/3` trên logic root-only cũ nhưng hai task-scene vẫn authority `IN_PROGRESS`, map đủ `2/2` và `provider_task_alive=true` | Không còn đúng |
| Sửa lỗi bằng cách tăng max recovery chung | Max thường vẫn là `3`; chỉ một authority-repair có marker durable, đủ scene authority và toàn bộ cancel/terminal/delivery/wallet guard | Không được làm theo cách cũ |
| Authority repair có thể mở fallback/provider submit | Repair chỉ poll hai task cũ; `provider_submit_allowed`, `automatic_resubmit_allowed`, `automatic_fallback_allowed` đều false | Đã khóa fail-closed |

Bằng chứng source hiện tại: one-shot RED `1 failed in 8.41s` -> GREEN `1 passed
in 5.74s`; protected `242 passed` và final strategy-inclusive `251 passed`, cùng
một warning dependency; compile/diff-check exit `0`. PR/deploy/live của correction vẫn là cổng riêng, nên `PV2-R01` còn
`IN PROGRESS` và không được ghi `LOCKED_LIVE_PASS` sớm.

## Đối chiếu root status và scene authority trong terminal classifier - 30/08/2026

| Chức năng/tài liệu cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| Chỉ hỏi scene authority khi root `continue_polling=true` | Job #28 có root false nhưng hai scene authority `IN_PROGRESS` và `provider_task_alive=true`; root là summary stale | Không còn đúng |
| Authority repair đã dùng thì không thể phân biệt lỗi classifier kế tiếp | Có đúng một classifier-repair marker cho payload authority-repair-used + worker-failed + pending; marker thứ hai bị chặn | Đã khóa bounded |
| `provider_in_progress` trên root failed luôn là terminal | Explicit exhaustion vẫn terminal trước; pending chỉ được giữ khi helper scene authority chứng minh task thật còn sống | Đã sửa theo authority |

Source evidence: RED `1 failed in 6.27s`, focused GREEN `4 passed in 4.65s`,
protected `252 passed` và một warning dependency. Không có provider submit, job mới
hay wallet mutation; live artifact/receipt/report vẫn chưa đạt.

## Đối chiếu summary rank và current task authority - 30/08/2026

| Chức năng/tài liệu cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| Rank `failed=4` luôn mạnh hơn `running=3` | Chỉ đúng trong cùng cấp authority; job #28 summary failed là historical, còn task-bearing `actual_provider_payload_status=IN_PROGRESS` là current authority | Không còn đúng |
| `scene_status_by_index` có thể ghi đè scene task đã map | Summary chỉ bổ sung scene chưa có task candidate; task đã map phải theo current provider payload | Đã sửa |
| Requeue thành công nghĩa là worker đã nhận job | Job #28 recovery count tăng lên `5`, nhưng attempts vẫn `5` và lock rỗng, chứng minh claim-scan terminal hóa trước CAS | Không còn đủ |

Bằng chứng source: claim integration RED `1 failed in 5.92s` -> GREEN `1 passed
in 5.14s`; focused `25 passed`; protected `252 passed` và một warning dependency.
Không có recovery marker, provider submit, job mới hay wallet mutation được thêm.

## Đối chiếu task identity và status authority source - 30/08/2026

| Chức năng/tài liệu cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| Cùng task ID thì status có rank số lớn hơn luôn thắng | Job #28 có historical event/root `FAILURE` cùng task ID nhưng per-scene current là `IN_PROGRESS`; identity bằng nhau, authority source khác nhau | Không còn đúng |
| Root canonical summary là current authority | Root summary có thể collapsed/stale; chỉ per-scene provider payload hiện tại hoặc completion có result thật là trusted sticky | Không còn đúng |
| Sticky running làm current FAILURE không terminal được | Current per-scene FAILURE cũng là trusted và vẫn thay running; chỉ historical event/root bị chặn | Đã khóa comparator |

Full production-shape RED `1 failed in 5.31s` -> GREEN `1 passed in 5.67s`;
focused `27 passed`; protected `252 passed` và một warning dependency. Correction
không thêm provider call, recovery marker, job hay wallet mutation.

## Đối chiếu giá khách và provider budget fallback - 30/08/2026

| Chức năng/tài liệu cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| Exact quote yêu cầu cả provider budget bằng giá khách | Chỉ ba trường customer quote phải bằng `144`; internal budget tier 400 là `212 Xu` để bao phủ Key4U `21.150,72 VND` | Không còn đúng |
| Fallback đắt hơn phải tăng giá khách | Owner giữ exact price và hấp thụ âm biên `6.750,72 VND`; customer charge không đổi | Không được tăng giá |
| Primary terminal cần tạo job mới | Dùng cùng job #28, fallback một lần/cảnh, idempotency riêng; primary không resubmit | Đã có blackbox/shared route |

RED `1 failed in 5.84s` -> GREEN `5 passed in 5.63s`; protected fallback/Key4U/
price/claim `88 passed in 9.34s`. Debug/recover/background source, quote mismatch,
missing confirm, delivered/charged và fallback count >=1 vẫn fail-closed.

## Đối chiếu truyền cost vào fallback router - 30/08/2026

| Chức năng/tài liệu cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| Có budget `212` là router tự biết cost Key4U | Router không suy đoán cost; request phải truyền riêng `fallback_provider_cost_xu=212` | Đã bổ sung boundary |
| Thiếu cost có thể bỏ qua vì candidate đã prevalidated | Live tier 400 phải chứng minh cả budget và cost; prevalidated không thay thế số đo đã khóa | Không được bỏ qua |

RED `1 failed in 8.29s` -> GREEN `1 passed in 5.56s`; protected fallback/Key4U
`19 passed in 6.76s`; compile/diff `0`. Production chỉ thêm một metadata field.

| Chức năng/tài liệu cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| Tính đúng cost context đồng nghĩa submit path tự enforce | Single-candidate Key4U trước guard vẫn submit khi cost `213>212` | Không còn đúng |
| Cost guard chỉ cần ở bước chuyển provider | Public fallback source phải chạy controlled policy trước mọi adapter submit, kể cả chain chỉ có Key4U | Đã bổ sung fail-closed |

Over-budget RED: Key4U `submit_calls=1`; GREEN chặn trước call. Within-budget
`212==212` vẫn gọi đúng một lần. Count-before-submit `0` cho phép attempt
hiện tại, `1` chặn retry. Spend safety `12 passed`, affected total
`49 passed`, compile/diff `0`.

## Đối chiếu claim state và worker payload - 30/08/2026

| Chức năng/tài liệu cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| Preclaim ghi result_json là worker tự nhận đủ | Worker payload builder chỉ copy route/default fields; job #28 mất quote `144`, budget/cost `212`, fallback scene và idempotency | Không còn đúng |
| Project Invoice đủ để dựng lại controlled fallback | Invoice lưu giá khách nhưng không mang live controlled authority; dựng lại thành `400/0/0` và chặn fallback | Không được tái dựng |
| Có thể truyền toàn bộ result_json sang worker | Chỉ allowlist controlled context khi recovery + terminal suppression + Key4U candidate cùng đúng | Đã cô lập |

Live RED attempts `6->8`, provider HTTP/usage `0`, wallet `200/0`.
Direct claim/hydrate `2 passed`, worker-to-scene `1 passed`; expanded branch
`97 passed + 4 failures` và clean cùng 4, focused branch `61 passed + 2` và
clean cùng 2, `NEW_FAILURES=0`.

## Đối chiếu SubDub Auto multi terminal-empty recovery — 31/08/2026

| Chức năng/tài liệu cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| Một terminal HTTP 200 rỗng rồi retry một lần là đủ | Recovery production nhận liên tiếp `2` response HTTP `200 completed` rỗng; probe kế tiếp cùng file/config trả `152` annotations, `149` word và `5` speaker | Không còn đúng |
| Recovery admin có thể dùng command message làm progress target | Command message không edit được; cùng recovery đã tạo `6` panel riêng thay vì cập nhật một panel | Không còn đúng |
| Same-job recovery chỉ có một attempt trong mọi trường hợp | Có đúng một correction thứ hai, chỉ cho Gemini HTTP `200` rỗng + `AUTO_CAST_MANUAL_REQUIRED` + no-charge/no-output; attempt tiếp theo vẫn bị chặn | Đã cô lập fail-closed |

Source evidence: RED `3 failed in 609.21s`; exact GREEN `3 passed in 6.56s`;
direct `36 passed`; protected `68 passed`; compile `0`. Đây chưa phải LIVE PASS:
MP4/receipt vẫn phải được đo sau deploy trên chính job `211844aa34788db33757`.

Pre-merge review bổ sung explicit safety + raw annotation authority: missing field,
artifact/message evidence hoặc nonempty rejected annotations đều không được correction.
RED `17 failed, 8 passed in 8.64s`; GREEN `25 passed in 563.13s`; expanded
`126 passed in 9.39s`.

Legacy job failure trước raw-observability deploy không được coi là terminal-empty.
Một Owner literal riêng chỉ thừa nhận **khoảng trống bằng chứng**, không backfill giá
trị raw; cả hai field phải cùng thiếu và marker chỉ dùng một lần. RED `3 failed in
6.70s`; GREEN `3 passed in 4.76s`; expanded `128 passed in 8.98s`.
Post-rebase: `128 passed in 561.56s`; full compile exit `0`.

Literal legacy ở first attempt bị review chặn: complete/partial raw evidence không
được biến thành ordinary CAS. RED `2 failed in 6.61s`; GREEN `4 passed in
556.37s`; full recovery module `30 passed`; compile `0`.
## Đối chiếu parser evidence Auto multi — 31/08/2026

| Trước correction | Hiện tại đo được | Trạng thái |
|---|---|---|
| Raw annotation >0 nhưng accepted word=0 không phân biệt được nguyên nhân | Durable state chỉ có aggregate counts + rejection code, không transcript/label/timestamp/raw payload | Đã bổ sung evidence |
| Một singleton/noise label làm hỏng toàn bộ response dù còn ≥3 speaker mạnh | Chỉ lọc khi weak words ≤2 và ≤2%, còn 3–8 speaker mạnh; mapper vẫn đòi phủ 100% cue và mọi strong label | Bounded filter, không bịa speaker |

Diagnostics RED `3 failed in 796.08s`; behavior RED `3 failed in 9.00s`;
behavior GREEN `3 passed in 19.32s`; propagation GREEN `2 passed in 638.78s`;
parser/blackbox `70 passed`; exact-two/timing `37 passed`; boundary `3 passed`;
combined `110 passed`; post-rebase `110 passed in 657.28s`; compile `0`.
Review mixed malformed RED `1 failed in 6.89s` -> GREEN `3 passed in 7.27s`;
final combined `111 passed`, compile `0`.
No provider call, MP4, or wallet mutation during source TDD.
## Đối chiếu Product Video provider-deferred claim — 31/08/2026

| Giả định cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| Lưu `next_poll_at` là đủ để worker chờ | Job #28 bị claim `32` lần trong một cửa sổ defer, attempts `8 -> 40` | Không còn đúng |
| Exact quote + Key4U ready có thể cấp fallback cho mọi scene stalled | Quyền Owner chỉ cấp scene 1 nhưng policy cũng mở scene 2 | Không được phép |
| Root controlled marker đại diện đủ cho scene authority | Phải đồng thời khớp root `fallback_scene_index`, scene controlled marker và Key4U candidate | Đã cô lập |

Correction chỉ thêm hai guard; provider adapter, Tail, quote, wallet và artifact
không đổi. RED `2 failed`; exact GREEN `2 passed`; focused `33 passed`;
protected `165 passed`; final combined sau mọi self-review `206 passed, 1 baseline
deselected in 28.88s`;
compile/YAML/diff/scope/secret `0`. LIVE MP4 vẫn chưa PASS.

## Đối chiếu Auto multi local acoustic authority — 01/09/2026

| Tài liệu/cơ chế trước | Source hiện tại đo được | Trạng thái |
|---|---|---|
| Provider diarization/crosswalk là speaker identity cuối cho Auto multi | Deepgram chỉ cấp strict word timeline; local CPU ONNX acoustic embedding dựng lại `3–8` speaker trên chính timeline đó | Không còn đúng sau khi branch này deploy |
| Undercluster `1–2` label gọi provider re-diarization | Legacy/provider sidecar bị force-fresh; active acoustic path không gọi provider crosswalk hoặc nhận expected-speaker hint | Đã bỏ khỏi active wrapper |
| Whole-run embedding đủ đại diện một người nói | Word units được chia thành subsegment `1.5s`/period `0.75s`; short region repeat-to-fill; exact resource đo `87` windows từ `18` regions | Không còn đúng |
| Global eigengap có thể chọn `k=1/2` rồi validator sẽ quyết định | Spectral selection chỉ đánh giá miền hợp lệ `k=3..8`, vẫn fail-closed nếu không ổn định; không có fixture-specific `k=5` branch | Đã sửa theo contract |
| Hai view phải giữ nguyên từng window label | Stability authority ở consumer acoustic-region level; resource gate đo `18/18` region labels ổn định giữa hai view | Đã sửa mức so sánh |
| Có thể lưu word/embedding/provider payload để debug | Durable state chỉ lưu model/algorithm/count/cluster/coverage aggregates; PCM, embedding, raw payload và transcript bị cấm | Đã giới hạn dữ liệu |
| Retry/correction có thể tạo job mới | Final CAS chỉ chuyển cùng job `#B4CB6D5FE8` từ attempt `3` lên `4`; attempt `5` và concurrent loser bị chặn | Đã khóa one-shot |

Model runtime source là `26,534,127` bytes, SHA-256
`9FEA6516...056A1`, CPU provider, notices bắt buộc. Exact offline resource proof
đo `18` regions / `87` windows / `174` embeddings / stable `k=5`; Task 10
fresh gate đo focused `281 passed in 10.88s`, resource `3 passed` hai lượt
(`22.68s`, `21.31s`), protected `78 passed in 513.92s`, compile/diff `0`.
Một comparator cũ thiếu strict-word/acoustic fake đã fail đúng production guard;
chỉ test harness được cập nhật, focused `2 passed`, production delta không đổi.
Những số này chỉ chứng minh source/resource. Production vẫn chạy code cũ cho tới
exact-SHA deploy; MP4/receipt của chính `#B4CB6D5FE8` vẫn là gate LIVE chưa hoàn tất.

### Đối chiếu fixed-vocal speaker authority v2 — 02/09/2026

| Cơ chế trước | Hiện tại đo được | Trạng thái |
|---|---|---|
| ASR word segmentation hoặc VAD góp phần quyết định số speaker | `k` được khám phá trên fixed vocal windows trước khi map ASR; hai ASR timeline khác nhau giữ cùng acoustic clusters `[9,18,26,25,11]` | ❌ Không còn đúng |
| Agreement cặp cao đủ chứng minh ổn định | Agreement `87.3518%` nhưng ARI chỉ `0.637`, nên hướng này đã bị revert | ❌ Chỉ số đẹp giả |
| Acoustic regions từ word/VAD là authority cuối | Fixed `1.5s/0.75s` windows trên UVR vocal stem, bốn percentile cùng `k=5`, core partition exact | ⚠️ Đã thay authority |
| Speaker count thay đổi khi ASR segmentation thay đổi | Exact fixture và independent timeline cùng `5` acoustic identities; ASR chỉ thay word-unit mapping | ✅ Đã tách trách nhiệm |
| Recovery cũ có thể gửi lại sau deploy | Previous literal đã consumed; chỉ fresh Owner authorization cho một same-job continuation sau exact runtime | ❌ Bị cấm |

Post-main evidence trên `ab267bed`: `57` recovery tests PASS, `307` focused/
protected PASS, `4` real-resource PASS; fixed-vocal call `139.76s < 300s`.
Production/live vẫn chưa PASS cho tới khi same job giao MP4 rồi receipt `0 Xu`.

### Đối chiếu one-shot version upgrade sau PR #974

| Giả định cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| Deploy algorithm v2 tự làm job v1 chạy lại được | Job vẫn có hai marker cũ đã consumed; runner cũ fail-closed trước pipeline | ❌ Không còn đúng |
| Xóa/reset marker cũ là đủ | Marker cũ phải giữ làm audit; v2 có marker riêng và chỉ cùng attempt `4/3` | ❌ Bị cấm |
| Có thể ghi v2 backend/version ngay lúc rearm | Giữ durable v1 cho tới khi inference v2 thật tạo evidence; tránh biến evidence dự kiến thành evidence đã chạy | ✅ Fail-closed |
| Fresh authorization có thể dùng command cũ | Chỉ script v2 mới sau exact deploy, chạy một lần cho same job; command cũ vẫn forbidden | ❌ Không được reuse |

Runtime read-only trên `c8e954a` chứng minh v2 model/CPU preflight PASS nhưng job
vẫn v1 và pre-ASR, charged `0`. Source rearm GREEN `24/24`; recovery `75/75`;
protected `331/331`; full compile exit `0`.

### Đối chiếu duration contract sau live runtime dd217036

| Giả định trước | Bằng chứng live hiện tại | Trạng thái |
|---|---|---|
| Integer ASR duration đủ chính xác cho fixed-vocal PCM | ASR truyền `134.0s`, PCM stereo đo `133.37542s`; lệch `0.62458s` lớn hơn guard `0.25s` | ❌ Không còn đúng |
| `AUTO_CAST_MANUAL_REQUIRED` lần này nghĩa là không tìm được speaker | Fresh path đã có strict word-timeline và tới local acoustic; durable aggregate Gemini lịch sử vẫn là `147/4/151`; failure xảy ra sau UVR, trước ONNX evidence vì duration mismatch | ❌ Chẩn đoán cũ quá rộng |
| Có thể gửi lại runner v2 sau khi sửa | Marker v2 đã true; chỉ một duration-repair marker exact-job mới được phép và vẫn cần fresh authorization | ❌ Bị cấm |
| Sửa duration cần đổi exact-two hoặc cluster threshold | Correction chỉ đo duration từ PCM frames ở Auto Multi helper; hai exact-two Git blobs giữ nguyên | ✅ Không cần mở rộng |

Local source hiện đo duration RED/GREEN `1 failed -> 1 passed`, repair
RED/GREEN `1 failed -> 1 passed`, `287` focused PASS; protected `323 passed +
1` failure baseline-equivalent, `NEW_FAILURES=0`. Correction chưa deploy và
không được coi là LIVE PASS cho tới khi cùng job giao MP4 rồi receipt.

### Đối chiếu strict-word Deepgram timeout sau runtime 899a93f

| Giả định trước | Bằng chứng live hiện tại | Trạng thái |
|---|---|---|
| Caller truyền `300s` thì Deepgram chắc chắn dùng `300s` | Non-diarization adapter bỏ tham số và diagnostic dùng default `60s` | ❌ Không còn đúng |
| Transcript rỗng chứng minh file không có lời | Receipt exact ghi `error=deepgram_timeout`; unit terminal sau `1m33s`, input/normalization PASS | ❌ Chẩn đoán sai |
| Timeout giữ nguyên qua mọi tầng | Diagnostic `FAIL/deepgram_timeout` bị đổi thành `deepgram_empty_transcript`, rồi unavailable/empty transcript | ❌ Mất classification |
| Fix timeout cần retry hoặc fallback | Chỉ forward timeout hiện có và preserve status qua adapter/ASR; retry/fallback additions `0` | ✅ Không cần mở rộng |

Local correction đo adapter RED/GREEN `1 failed -> 1 passed`, ASR RED/GREEN
`1 failed -> 1 passed`, timeout `10 passed + 7 subtests`, direct impact `90
passed + 7 subtests`, combined `194 passed + 7 subtests`. Production chưa đổi
cho tới deploy; cùng job vẫn chưa có MP4/receipt.

### Đối chiếu chức năng nạp thủ công QR

| Chức năng gốc | Hiện trạng đo được | Trạng thái |
|---|---|---|
| Chọn mệnh giá rồi chọn nguồn thanh toán manual | Callback `manual|start|<pkg>|<uid>` và `/thucong <pkg>` lưu draft trong `USER_BILL_STATE`; không tạo `payos_orders` (`2 passed`, cả hai count `0`) | ✅ Còn dùng |
| Hiển thị QR/hướng dẫn theo số tiền và phương thức | Một `send_photo` chứa amount/Xu/nội dung chuyển khoản; QR thiếu file thì trả lỗi no-charge (`2 passed`) | ✅ Còn dùng |
| Khách gửi bill để admin đối soát | Ảnh bill tạo `pending_deposits.status=pending_admin_review`, giữ credits và manual credit event dương bằng `0`; duplicate `file_unique_id` bị chặn (`2 passed`) | ✅ Còn dùng |
| Admin duyệt bill rồi mới cộng Xu | Bước đầu chỉ tạo confirmation; bước hai transaction theo `deposit_id` tạo đúng một `manual_deposit` event và đổi `approved`; batch `47 passed` | ✅ Còn dùng |
| Admin từ chối bill | `manual|reject|<deposit_id>` chỉ đổi đúng hàng sang `rejected`, hàng khác không đổi, credit manual `0` | ✅ Còn dùng |

#### Chỗ tài liệu cũ không còn đúng

- Nhánh manual package cũ từng gọi `create_order(... order_type="manual_topup")`
  ngay khi khách mới chọn mệnh giá. Điều đó tạo hàng `payos_orders` trước khi
  có bill thực tế; RED đo được `payos_orders=1`. Hiện đã tách đúng: draft
  manual không tạo PayOS order, deposit chỉ tạo sau ảnh bill/TXID.
- Chỉ kiểm tra `tx_hash` không đủ cho ảnh bill vì Telegram có thể gửi lại cùng
  `file_unique_id`. RED đo được lần gửi thứ hai vẫn `ok=true`; hiện guard trả
  `duplicate_file_unique_id` trước INSERT.
- `admin approve` phải gắn với `deposit_id`, không dùng pending mới nhất theo
  user khi có nhiều bill. Test deposit-scope giữ hàng thứ hai pending và chỉ
  một credit event cho hàng thứ nhất.

#### Bổ sung sau review transaction — 04/09/2026

Bản hiện tại tách rõ hai bước trong cùng `BEGIN IMMEDIATE`: CAS status/approved
fields một lần, sau đó cập nhật metadata trên chính hàng đã `approved`. Vì vậy
zero-row CAS rollback toàn bộ và không cộng Xu; khi CAS thắng, metadata không
bị bỏ qua bởi điều kiện status cũ. Test `test_manual_approval_keeps_post_approval_metadata`
đã đo đúng `payment_market=VN`, `domestic_eligibility=1` và
`successful_topup_ordinal=7` trên `deposit_id=1`.

#### Chỗ UI QR cũ không còn đúng — 04/09/2026

Nút `Tôi đã chuyển khoản / gửi bill` nằm trên QR photo nhưng callback cũ cố
`edit_message_text` trên chính photo, khiến Telegram từ chối với `BadRequest`.
Hiện callback sử dụng fallback render tương thích photo, rồi khách mới gửi bill
để tạo `pending_admin_review`. Không tạo card admin hoặc cộng Xu chỉ từ click;
card duyệt được tạo sau ảnh bill/TXID để giữ chống fake bill.

### Đối chiếu Auto Multi private context và attribution — 04/09/2026

| Giả định/tài liệu cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| Vá hai pending-state write là đủ giữ context | Bốn `_pipeline_*` field phải còn qua prepare, translation và state trả cho classifier/TTS/mux; full-chain invariant đã đo | ⚠️ Mở rộng gate, không mở rộng production lane |
| Đếm speaker và voice ID bằng nhau đủ chứng minh lồng đúng người | Tập speaker đi TTS phải bằng tập speaker acoustic; mỗi cue có một speaker và mỗi speaker giữ đúng một voice; terminal proof cần `auto_multi_attribution_verified=true` | ❌ Không còn đủ |
| Source workspace mất thì phải upload hoặc tạo job khác | Same-job runner có thể dùng stored Telegram `file_id`, nhưng chỉ sau exact size/MIME/SHA và atomic-write preflight trước CAS | ❌ Không tạo job mới |
| Fixture chỉ cần nằm trong range `3–8` | Range chung vẫn `3–8`, nhưng exact fixture `83DE97B7...` hiện đo ổn định đúng `k=5`; lệch phải forensic | ⚠️ Case acceptance được pin bằng resource evidence |
| Voice ID khác nhau chứng minh âm giọng khác nhau | ID mapping được gate local; acoustic distinctness của tiếng tổng hợp phải đo trên MP4 thật bằng ngưỡng hiệu chuẩn, chưa có artifact thì chưa được tuyên bố | ⚠️ Chờ LIVE artifact |

Source hiện tại giữ engine ONNX/model/cluster đã triển khai, không làm lại từ đầu.
Gate local đo `365 passed`, provider-stub full chain `1 passed`, exact fixture
fixed-vocal `1 passed in 136.87s`, compile/diff sạch; provider/production-DB/
wallet mutations đều `0`. Đây chưa phải deploy hoặc LIVE PASS.

### Đối chiếu Telegram file identity sau live runtime b5a97285

| Giả định cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| Token thứ ba của SubDub `job_key` là Telegram `file_id` | Token này là `file_unique_id` dài `15`, chỉ dùng idempotency và không gọi `get_file` được | ❌ Sai authority |
| Chỉ lưu `input_save.file_id` là đủ | Intake phải lưu song song full downloadable `file_id` và stable `file_unique_id` | ⚠️ Tách hai vai trò |
| Recovery có thể gán unique ID cho cả bốn field ID | `source/video_file_id` chỉ nhận full ID distinct; `source/video_file_unique_id` phải khớp job key | ❌ Bị cấm |
| Nếu recovery cũ chứa ID sai thì ưu tiên nó | Alias bằng unique ID bị bỏ; resolver dùng full ID tốt còn lại, nhưng nhiều full IDs mâu thuẫn phải fail-closed | ✅ Zero-loss migration |

One-shot invocation `8dfa559e...` đã chứng minh lỗi trước CAS/provider và không
tiêu context marker. Vì full ID lịch sử không còn trong `20` DB backups hoặc `2`
job backups, chính job cần byte-identical artifact restore dưới authorization mới
sau khi correction được deploy; không tạo replacement job.

### Đối chiếu nguồn audio cho Auto Multi acoustic sau runtime 9715b6f0

| Giả định cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| Normalized video phù hợp cho cả render và speaker embedding | Audio normalized bị resample `44.1→48kHz`; resample lại `48→44.1kHz` làm fixed-vocal speaker count unstable | ❌ Không còn đúng |
| Dịch/TTS fail ở 5% | Deepgram đã PASS `145` words; failure nằm sau ASR và trước translation tại acoustic owner | ❌ UI terminal che stage thật |
| Cần thay pipeline dịch/TTS bằng lane khác | Translation, per-cue TTS, mux và delivery đã là shared pipeline; chỉ acoustic input path cần sửa | ✅ Giữ shared lane |
| Original source không cần sau normalization | Exact Auto Multi acoustic phải dùng original hash-locked audio; normalized copy vẫn dành cho ASR/render | ⚠️ Tách source theo mục đích |

### Đối chiếu Auto Multi acoustic runtime budget sau runtime a0c45d4

| Giả định/tài liệu cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| Budget acoustic cố định `300s` đủ cho mọi video Auto Multi | Wrapper dùng `247s` cho source `133.37542s`; direct lane hỗ trợ tới `300s`, nên budget phải suy ra từ PCM duration và có cap | ❌ Không còn đúng |
| `acoustic_failure_unknown` nghĩa là engine không có cause | Bộ lọc chỉ nhận `acoustic_*`, trong khi engine phát sinh cả `fixed_vocal_*`; cause hợp lệ bị bỏ | ❌ Sai observability |
| Cùng video luôn cho đúng một Deepgram timeline | Hai call đều `145` words nhưng timing hash khác; `3` timestamp rows lệch tối đa `80ms` | ❌ Provider timing có biến thiên |
| Fix cho job mẫu cần hard-code SHA hoặc `k=5` | Production chỉ dùng measured PCM duration; range engine vẫn `3–8`. `k=5` chỉ là acceptance của fixture regression | ✅ Không fixture branch |
| PASS một timeline đủ chứng minh mapping bền | Hai timing-only variants đều qua exact wrapper với `k=5`, `37` units, `23` cues và đủ năm speaker; resource gate giữ một variant không chứa lời thoại | ⚠️ Bắt buộc comparator biến thiên |

Correction không đổi clustering threshold, model, translation, TTS, mux,
delivery, pricing/wallet hoặc exact-two. Local evidence: timeout/observability
`8 passed`, Auto Multi `338 passed`, exact-two `37 passed`, resource thật `5
passed`; LIVE artifact của chính `#B4CB6D5FE8` vẫn là gate cuối.

### Đối chiếu Auto Multi full media duration sau PR #995

| Giả định/tài liệu cũ | Bằng chứng hiện tại | Trạng thái |
|---|---|---|
| Word/cue cuối có thể làm duration acoustic input | Cue cuối `126.505s`, media `133.37542s`; cắt theo cue tái hiện chính xác `fixed_vocal_speaker_count_unstable` | ❌ Sai authority |
| Dùng original source là đủ | Original đúng nhưng vẫn fail nếu chỉ giải mã đến last-speech end | ⚠️ Cần đủ media duration |
| Lỗi nằm ở translation/TTS vì UI dừng `5%` | Failure xảy ra trước translation/TTS/mux; truncated PCM fail, full PCM PASS 3/3 | ❌ UI không phải stage authority |
| Sửa cần hard-code fixture duration | Production ffprobe chính selected original source của từng video; không có exact SHA/job/k | ✅ Tổng quát mọi video hợp lệ |

Follow-up chỉ đổi PCM extraction boundary và một exact-job rearm marker. Không
đổi ASR text, translation languages, voice mapping, mux, delivery hoặc tiền.

### Đối chiếu pending Auto Multi lane marker sau PR #996

| Giả định/tài liệu cũ | Bằng chứng hiện tại | Trạng thái |
|---|---|---|
| Giữ `_pipeline_*` là đủ nhận dạng lane | Pending whitelist bỏ `auto_speaker_lane`; `voice_selection_mode` một mình không thỏa `is_auto_multi_speaker_state` | ❌ Thiếu marker công khai |
| Full-duration code deploy thì chắc chắn chạy | Diagnostic thật sau pending vẫn chọn normalized + `126.505s`, nên nhánh exact Multi không chạy | ❌ Code có nhưng route sai |
| Cần sửa engine acoustic | Chỉ thêm marker lane làm diagnostic đổi sang original + `133.375s` và acoustic PASS | ✅ Engine giữ nguyên |

Correction là một field whitelist, áp dụng cho mọi Auto Multi state, không chứa
fixture/job/k. Exact-job script chỉ là CAS recovery cho live đã consumed marker.

### Đối chiếu raw acoustic cluster và speech speaker — 05/09/2026

| Giả định/tài liệu cũ | Bằng chứng hiện tại | Trạng thái |
|---|---|---|
| Raw acoustic `k=5` đồng nghĩa video có 5 người nói | Raw label 0 có 9 core windows nhưng overlap word support 0; targeted ASR vocal/gốc đều empty | ❌ Không còn đúng |
| Bắt mọi raw cluster phải có word sẽ bảo vệ attribution | Nó làm cả lane fail khi nhạc nền tạo cluster phi lời | ❌ Quá chặt sai tầng |
| Gán một word gần nhất cho missing cluster | Assignment loss có thể nhỏ nhưng targeted ASR chứng minh không có lời; gán sẽ bịa người nói | ❌ Bị cấm |
| Retry Deepgram sẽ tự hồi phục | Hai fresh calls D/E liên tiếp đều thiếu raw label 0 | ❌ Không triệt để |
| Effective count nên lấy từ speech support | Raw audit giữ `5`; effective `4`, mọi 145 words giữ nguyên và 4 voice map ổn định | ✅ Authority đúng |

Fixed-vocal v3 không dùng expected speaker count, provider label hoặc fixture
hash. Nó chỉ loại cluster có zero dominant-overlap word support; dưới 3 effective
speakers vẫn fail-closed. Ma trận độc lập đã PASS raw count `4..8` với label
phi-lời ở nhiều vị trí và full-chain toàn bộ effective count `3..8`; vì vậy
fixture chỉ là regression evidence, không phải điều kiện điều khiển production.

| Giả định/tài liệu cũ | Bằng chứng hiện tại | Trạng thái |
|---|---|---|
| Recovery command có `reply_text` là đủ để dùng pipeline | Pipeline tạo MP4 validated nhưng delivery engine cần `reply_video`/`reply_document`; không có method thì không hề gọi Telegram media API | ❌ Không còn đúng |
| Delivery lỗi phải chạy lại ASR/TTS/mux | MP4 `18,171,909` bytes đã H.264/AAC PASS; chỉ cần CAS delivery-only và chống replay provider | ❌ Tốn phí và tạo rủi ro trùng |
| Có MP4 trên đĩa đồng nghĩa đã LIVE PASS | Chưa có Telegram video message ID và receipt ID thì vẫn chưa PASS | ✅ Giữ fail-closed |
| Root job luôn giữ đủ marker/selection sau terminal failure | Failure debug snapshot có thể chỉ giữ artifact/output fields và làm mất job-key/marker | ❌ Phải đối chiếu DB + manifest + cache + sidecar + SRT trước delivery-only |

### Đối chiếu v4 sau cleanup — 07/09/2026

| Ghi trong tài liệu/case cũ | Hiện tại đo được | Trạng thái |
|---|---|---|
| Fixture raw `k=5` nhưng effective `k=4` là acceptance | v4 resource gate yêu cầu raw/effective `5/5`, supported labels `[0,1,2,3,4]`, registers `[high,low,low,high,low]`, coverage `145/145` | ⚠️ Cũ là lịch sử v3, không dùng cho v4 |
| Có MP4 v3 bốn voice thì có thể giao lại | Production row đã delivered v3 với video message `28112`, receipt `28113`, artifact `18,171,909` bytes; v4 runner lưu IDs dưới history và chặn legacy delivery | ❌ Không còn đúng |
| Geometry chỉ cần renderer trả bytes | v4 preflight cần ffprobe trước pipeline; final probe phải giữ `854x480` display ratio, rotation `0`; portrait bị fail-closed | ❌ Không còn đúng |
| Một execution recovery cũ đủ cho mọi correction | v4 dùng CAS marker riêng, cùng internal job, source SHA/bytes mới, nonce mới; không tạo job thứ hai và không replay command cũ | ❌ Không còn đúng |
| Cả hai so sánh base/shift và base/aggregate đều phải đạt `0.95` | Live có base/aggregate `1.0`, đủ `5/5` speaker và đúng register nhưng shifted perturbation `0.915254`; pairwise quorum 2/3 giữ nguyên threshold và vẫn chặn khi không pair nào đạt | ❌ Chốt all-view quá cứng gây fail giả ở 5% |
| Video đã gửi thì snapshot debug cuối luôn giữ đủ acoustic/cast proof và receipt | V4 message `28129` đã gửi nhưng mutable acoustic bundle không được merge vào `result.state`; status-panel timeout khiến receipt bị chặn an toàn | ❌ Cần durable proof merge và receipt-only closeout, tuyệt đối không render/gửi video lại |

### Đối chiếu public access và continuity Auto Multi — 07/09/2026

| Giả định cũ | Bằng chứng hiện tại | Trạng thái |
|---|---|---|
| Owner chạy được nhưng khách fail nghĩa là SubDub còn khóa theo tài khoản | Runtime read-only cho user non-admin: cả `4/4` lane canonical đều `allowed_public` sau Confirm; Auto Multi menu/route/capacity đều true | ❌ Không còn đúng |
| Job khách `#66C9613DF7` fail `5%` do ngôn ngữ | Job đã qua `allowed_public`; blocker chính xác là `fixed_vocal_demix_busy`, trước translation/TTS, và `charged_xu=0` | ❌ Không phải ngôn ngữ |
| Local acoustic lock bận thì fail ngay là an toàn | Với public concurrency, fail tức thì làm khách thứ hai rơi ở `5%`; correction chờ bounded tối đa `1200s`, rồi mới cấp đủ processing budget | ⚠️ Phải xếp hàng fail-closed |
| Gender của từng window có thể quyết định luôn speaker identity | Một outlier window có thể bẻ cùng nhân vật sang register khác; correction lấy acoustic identity ổn định trước, rồi majority strong-gender evidence chốt một register cho identity đó | ❌ Gây đổi nữ/nam giữa cảnh |
| Hai nhân vật cùng nữ hoặc cùng nam có thể gộp để ổn định giọng | Test mới giữ hai acoustic identity khác nhau dù cùng register; voice allocator hiện hữu tiếp tục cấp voice distinct theo speaker | ✅ Không gộp người |
| Identity candidate bị từ chối vẫn có thể cung cấp register cho gender labels | RED tái hiện candidate `2 high/1 low` bị từ chối nhưng register rò sang partition `1 high/2 low`, làm case hợp lệ fail-closed | ❌ Register chỉ được dùng khi cùng partition thật sự được chọn |
| Admin và khách cần hai thuật toán Auto Multi khác nhau | Job khách `#E061920890` đã qua `allowed_public` và vào cùng local acoustic engine; comparator `allow_admin=False/True` cho cùng call order/output | ❌ Dùng một executor, chỉ khác gate/settlement |
| Không có pairwise global quorum `0.95` thì mọi acoustic evidence đều vô dụng | Ba view có thể lệch ở các boundary khác nhau nhưng vẫn đồng thuận theo từng window; per-window consensus chỉ hợp lệ khi khớp từng view `≥0.95` và hậu kiểm support/gender PASS | ⚠️ Giữ fail-closed nhưng không fail giả |
| `fuser` đủ bảo vệ mọi file trong Local Bot API data khỏi cleanup | Durable binlog có thể đóng ngắn giữa rotation; cleanup coi nó là artifact cũ, lần TQueue GC sau làm process fatal và callback nhận `502` | ❌ `*.binlog*` phải tuyệt đối do Local Bot API sở hữu |

### Đối chiếu thông tin SubDub và nguồn acoustic của khách — 08/09/2026

| Giả định/copy cũ | Bằng chứng hiện tại | Trạng thái |
|---|---|---|
| Auto nhận tối đa `16` người nói | Auto 2 dùng đúng `2`; fixed-vocal Auto Multi hỗ trợ `3–8` speaker (`MIN_SPEAKERS=3`, `MAX_SPEAKERS=8`) | ❌ Copy cũ đã bỏ |
| Menu chỉ cần ghi “chọn loại nội dung” | Runtime có đúng `4` lane public và nhiều kiểu giọng; khách cần biết MP4 là kết quả chính, SRT tải ở màn kết quả | ⚠️ Đã đồng bộ catalog |
| Admin và khách cần catalog khác nhau | `localized_menu_content(..., is_admin=False/True)` cho cùng text/callback map; chỉ gate/settlement khác | ❌ Không tách presentation |
| Có `source_sha256` gốc là acoustic chắc chắn đọc file gốc | Job `#76EAF3A29A` giữ hash gốc nhưng path override trỏ vào file normalized nên vẫn fail `fixed_vocal_gender_partition_unstable` | ❌ Phải giữ path bytes gốc |
| Mọi job khách dừng đều là lỗi acoustic | `#E937B761F8` đã qua ASR/translation và chỉ hết hạn xác nhận exact quote | ❌ Phân loại theo durable state |

Correction giữ hai source authority trong cùng workspace: bản gốc chỉ cho
Auto Multi acoustic; bản normalized cho ASR/render. Không chứa user/job/SHA
fixture branch và không đổi Auto 2, provider routing, giá hay logic ví.

### Đối chiếu Admin route và customer exact-resume — 08/09/2026

| Giả định cũ | Bằng chứng hiện tại | Trạng thái |
|---|---|---|
| Có nhánh admin trong `menu_content()` thì nút `menu|admin` sẽ mở Admin Control Center | Callback live luôn gọi `localized_menu_content()`; dispatcher này trước đó thiếu đúng nhánh `action=admin` và rơi về main menu | ❌ Phải route tại dispatcher live |
| Exact cache và sidecar phải có timestamp tuyệt đối giống nhau đến từng ms | SRT serialize/parse của job khách tạo `16254 ms`, trong khi signed sidecar hợp lệ giữ `16255 ms`; toàn bộ hash khác đều khớp | ⚠️ Cho phép đúng sai số lượng tử hóa `1 ms` |
| Khách fail exact-resume thì cần chạy lại ASR/translation hoặc dùng pipeline riêng | Loader có thể khôi phục timing/cue ID từ sidecar đã xác minh và trả cùng prepared state với `asr_provider=cached_auto_exact_receipt`, không translation replay | ❌ Dùng chung pipeline, không replay |
| Nới timing đồng nghĩa bỏ fail-closed | Chỉ drift `<=1 ms` được restore; `>1 ms`, sai số cue, thiếu entry hoặc sai hash vẫn bị từ chối bởi các guard hiện hữu | ✅ Integrity giữ nguyên |

Correction không thay Admin engine, Auto 2, acoustic/voice, provider routing,
giá, settlement, PayOS hay ví Xu.

### Đối chiếu customer exact-confirm acoustic state — 09/09/2026

| Giả định cũ | Bằng chứng hiện tại | Trạng thái |
|---|---|---|
| Sidecar đủ `5` speaker thì customer resume chắc chắn giống Admin | Job `#9F5AECE9AD` giữ sidecar hợp lệ nhưng exact resume state mất chín mảng acoustic do serializer chỉ nhận scalar; classifier trả manual-required | ❌ Durable boundary chưa parity |
| Có thể chạy lại acoustic/ASR để bù state mất | Cache còn `26/26` cue và signed sidecar đủ bundle; chạy lại vừa tốn thời gian vừa có thể đổi speaker | ❌ Phải reuse authority cũ |
| Khôi phục mảng từ JSON bất kỳ là đủ | Chỉ acoustic bundle từ sidecar đã SHA-verify, semantic-validate với runtime constants và khớp mọi scalar hiện hữu mới được nhận | ✅ Fail-closed |
| Fix customer cần thay thuật toán Admin hoặc Auto 2 | Chỉ serializer/loader của customer exact-price seam thay đổi; non-Multi short-circuit trước helper | ❌ Không đụng luồng đã khóa |

### Đối chiếu quy tắc Confirm khách — 09/09/2026

| Giả định cũ | Bằng chứng hiện tại | Trạng thái |
|---|---|---|
| Admin có thể bỏ exact-price prompt nhưng khách phải xác nhận lại | Cùng `subdub_final_confirmed_state` đã được khách xác nhận ở edge trước đó; prompt thứ hai chỉ là điều kiện Admin-only cũ | ❌ Đã sửa |
| Bỏ prompt thứ hai nghĩa là bỏ kiểm giá hoặc kiểm Xu | Exact word/price vẫn được tính, balance vẫn kiểm trước claim; receipt/CAS và settlement không đổi | ✅ Giữ an toàn |
| Admin và khách chạy hai executor khác nhau | Cả hai vào cùng pipeline; chỉ `is_admin` quyết định settlement | ✅ Parity |
| Có thể gửi lại Confirm nhiều lần | Receipt claim `consumed`/CAS và marker hiện hữu chặn duplicate; one-confirm regression đã PASS | ✅ Idempotent |

### Auto Multi duration metadata — 12/09/2026

| Giả định cũ | Bằng chứng hiện tại | Trạng thái |
|---|---|---|
| Provider duration và media duration luôn cùng độ chính xác | Job `#3AF963F281` đo media `180.545s`, normalized audio `180.566333s`, còn provider metadata `181s`; parser strict cũ loại toàn bộ word timeline | ❌ Không còn đúng |
| Gặp sai khác duration thì bỏ cả timeline | Metadata số nguyên làm tròn với chênh `<0.5s` được dùng làm bound kiểm tra, word cuối vẫn clamp về media duration; chênh `>=0.5s` vẫn fail-closed | ✅ Đã sửa có giới hạn |
| Mã `ACOUSTIC_WORD_TIMELINE_REQUIRED` đủ để vận hành | Reject hiện lưu thêm reason/index/count aggregate, không lưu raw transcript, text hoặc timestamp | ⚠️ Cần dùng field chẩn đoán mới |
| Terminal word có đuôi timestamp vượt bound thì phải bỏ toàn bộ timeline | Job `#B1CED79982`, `#E1B3795806` và `#AAC3C1FFC7` đều có `629` words, reject ở terminal index `628`; duration provider có thể phân số hoặc làm tròn và không được dùng làm điều kiện bắt buộc. Nếu terminal word giao cắt media (`start < media_duration < end`) với span timestamp `<=2.5s`, hệ thống kẹp `end` về media duration; word giữa/ngoài media hoặc span `>2.5s` vẫn bị chặn | ✅ Guard theo ngữ nghĩa, không theo fixture |
| Timestamp word kề nhau phải tuyệt đối không overlap | Job dọc `#5B542A4380` đã qua Deepgram với `53` khối nhưng ONNX loại `629` words bằng `acoustic_word_time_invalid`; parser cho monotonic start còn validator cấm mọi `start < previous_end` | ❌ Validator chấp nhận adjacent overlap `<=0.35s`; unit/group end và speech/PCM compaction dùng union interval, overlap lớn hơn vẫn fail-closed |
| Video dọc làm Auto Multi fail ở 5% | Source `1080x1920`, rotation `0` đã normalize; job fail trước geometry/mux tại validator word timeline | ❌ Không liên quan tỷ lệ màn hình |

### Auto Multi measured-PCM tail repair — 14/09/2026

| Giả định trước | Bằng chứng và quy tắc hiện tại | Trạng thái |
|---|---|---|
| Duration orchestration làm tròn có thể dùng trực tiếp cho local acoustic | Job `#A5F1F9CB0A` ghi `181000ms`/`629` words nhưng source audio PCM đo `180.545s`; validator phát `acoustic_word_time_invalid` trước translation/TTS/mux | ❌ Không còn đúng |
| Có thể bỏ toàn bộ timeline khi chỉ phần đuôi vượt EOF do rounding | Runner Auto Multi giữ nguyên start/index/text, kẹp các word giao cắt EOF khi gap declared–measured `<=0.5s` và span `<=2.5s`; word bắt đầu ngoài EOF, span dài, malformed/reversed/duplicate vẫn fail-closed | ✅ Sửa đúng boundary, không nới chung |
| Sửa duration phải đổi model, clustering, Auto 2 hoặc pricing | Correction chỉ nằm ở `services/subdub_blackboxes/auto_multi_speaker.py`; model, validator core, Auto 2, translation/TTS/mux/delivery và settlement không đổi | ✅ Cô lập |

Evidence source: ONNX `136`, blackbox `68`, continuity `7`, recovery `162`,
provider-fallback `56`, exact-two `3` passed; changed-file compile và
`git diff --check` exit `0`. Chưa có live MP4/receipt cho correction nên chưa
được ghi `LIVE PASS`.

## Ghi chú zero-state correction — 24/09/2026

| Giả định cũ | Hiện tại | Trạng thái |
|---|---|---|
| Danh sách rỗng không cần reset pending | Xóa pending trước khi render empty state | Đã sửa |
| Test module pass là runtime pass | Test gọi embedded handler; deploy/LIVE vẫn tách riêng | Giữ nguyên nguyên tắc |

## Admin Runtime shortcut — 06/10/2026

| Nhãn/cách hiểu cũ | Hành vi nguồn hiện tại | Điều chỉnh S12.13 |
|---|---|---|
| `🧬 Runtime` có thể được hiểu là tra trạng thái trực tiếp | 3 shortcut cùng phát `menu|system_runtime_help`, mở `system_help_text("runtime")` | PR #1379 đã deploy `2099eb3`, nhãn là `📘 Hướng dẫn Runtime`; callback giữ nguyên |

## Admin Billing guide labels — 06/10/2026

| Nhãn/cách hiểu cũ | Hành vi thực tế qua handler | Điều chỉnh S12.14 |
|---|---|---|
| Pending/Duyệt/Từ chối bill và PayOS Test giống nút tác vụ | 4 callback chỉ render lệnh `/pending`, `/duyet`, `/tuchoi`, `/payos_test_plan`; fixture xác nhận Back về Billing và chặn user thường | PR #1380 đã deploy `74a8d86f`; đồng bộ 7 nhãn, không thay đổi thanh toán |

## Runtime guide Back origin — 06/10/2026

| Cách hiểu cũ | Bằng chứng qua handler | Điều chỉnh S12.15 |
|---|---|---|
| Runtime-help Back luôn về đúng màn vừa mở | Hai module phát cùng callback không chứa nguồn, cả hai Back về `menu|system`: 2 RED | PR #1381 đã deploy `0929d61a`; hai callback mới giữ module nguồn, legacy fallback giữ nguyên. Local/Ubuntu CI route tests đạt |

| Nút Preview/Select cũ vẫn trỏ đúng kết quả cũ sau một lần tìm mới | Callback chỉ có `action|index`; cache mới thay snapshot cũ theo user nên nút cũ đã dispatch qua handler sang item mới: Music chọn `Track B`, Pixabay Preview đọc item B | S12.17 thêm UUID snapshot + product-context check; callback legacy, sai user, sai context, hết 10 phút hoặc index sai dừng trước helper; 19 test route local đạt, CI/PR/deploy còn chờ |

## Admin Security/DB Back — S12.19, 07/10/2026

| Cách hiểu cũ | Bằng chứng thực tế | Điều chỉnh |
|---|---|---|
| DB Status/Security Log Back giữ đúng nơi mở màn | Hai keyboard cũ về Admin root; cross-link giữa hai màn thiếu origin | PR #1384 mang origin trên callback, giữ qua refresh và trả đúng màn phát nút khi backup; 24 regression đạt, CI/deploy bản cập nhật còn chờ |

## Module Admin sang màn con — S12.20, 07/10/2026

| Cách hiểu trước | Bằng chứng | Hiện trạng |
|---|---|---|
| Back của mọi màn con giữ module đã mở nó | 7 entry qua handler thật quay về hub cũ/Admin root | Origin được mang qua 7 entry và refresh; 27 regression đạt. Triển khai S12.20 còn chờ; S12.19 đã deploy `3557b97a` |

## Queue confirmation-guide Back — S12.21, 07/10/2026

| Cách hiểu trước | Bằng chứng | Hiện trạng |
|---|---|---|
| Back/Hủy của xác nhận từ Queue về đúng màn trước | 3 entry về unfreeze/freeze/refund guide chưa mở từ Queue | Origin giữ qua prompt và acknowledgement; 30 regression + 4 focused đạt, thao tác freeze/refund nguyên vẹn. S12.21 đang chờ delivery; S12.20 đã deploy `406280d6` |

## Góp ý admin inbox — S12.22, 07/10/2026

| Cách hiểu trước | Bằng chứng | Điều chỉnh |
|---|---|---|
| Inbox đọc-only có điều hướng và đủ dài để chứa 15 góp ý | Ba nhánh thiếu footer; fixture 15 dòng cho tin 6.937 ký tự | Hai renderer dùng keyboard/chunk helper sẵn có; đủ 15 mục, tin dưới limit, Back/Home ở tin cuối. 35 regression đạt; S12.22 delivery chưa xong |

## Ticket hub/read-only panels — S12.23, 07/10/2026

| Cách hiểu trước | Bằng chứng | Điều chỉnh |
|---|---|---|
| Ticket hub/Thống kê/Mẫu trả lời Back giữ màn vừa mở | Hub và panel dùng chung Back về Admin root | UI keyboard có parent và callback panel mang origin; 24 regression + 4 focused đạt, thao tác ticket nguyên vẹn. S12.23 delivery còn chờ; S12.22 đã deploy `8faa35eb` |

## Pricing Top-up return route — S12.35.3

| Cách hiểu trước | Bằng chứng thực tế | Hiện trạng |
|---|---|---|
| Mọi nút Nạp Xu từ Bảng giá có thể quay lại Pricing main | Baseline RED: 5 tuyến Account Pricing; mở rộng phát hiện 14 locale ngoài VI/EN/ZH dùng Catalog fallback và một route từ emitter Xu cũng mất trang cha. | Menu Top-up mang origin token allowlist để Back về đúng màn đã phát nút; 19 test nhóm Pricing/Top-up/credit-guide đạt trong `93.459s`, gồm 25 emitter→handler→Back cycles; 7 callback thanh toán, Home, actor và byte limit giữ nguyên. PR #1406 merged, exact-SHA bot-only deploy #37589150697 SUCCESS, runtime SHA/blob khớp, ba services active, health `ok`. Manual Telegram QA chưa thử; warning worker SHA mismatch có trước deploy và không được sửa ở PR UI này. |

## Lệnh `/pricing_xu` — Back từ Nạp Xu — S12.35.4

| Cách hiểu trước | Bằng chứng thực tế | Hiện trạng |
|---|---|---|
| Lệnh `/pricing_xu` mở Nạp Xu rồi Back về chính trang Xu | RED qua command emitter và registered Menu/Pricing handlers: callback thiếu origin nên Back về `pricing|main` | Sửa callback của keyboard do riêng lệnh phát ra; 20 test offline đạt trong `137.681s`, gồm callback thật phát ra từ command và đường Back qua handler đã đăng ký. Test-file compile/diff-check đạt; full local `bot.py` compile chưa xác minh sau giới hạn 7 phút. PR/CI/runtime/manual QA còn chờ. Không đổi giá/payment/wallet/engine/provider hay AutoPost. |

## Đối chiếu batch UI cuối — 08/10/2026

| Cách hiểu cũ chưa đủ | Bằng chứng qua handler | Hành vi đã sửa trên batch |
|---|---|---|
| Copy ở Kho Prompt giữ nguyên backstack và gửi sang Meta | Copy chỉ render lại, nhãn sai; Back đổi từ `lib_back` sang Free Tools (3 RED) | Hướng dẫn sao chép thủ công, nhãn Copy và keyboard của item giữ exact-list Back; GREEN 1 method |
| Marketing CSKH đã giữ nguồn sau mọi bước | Plan chọn gợi ý giữ nguồn, nhưng 6 follow-up và custom brief quay về Admin (7 RED) | Hai renderer dùng origin CSKH đã xác nhận; GREEN 5 tests |
| Token search đã bảo vệ mọi nút Memory | Chỉ Back kiểm token; View/Delete cũ vẫn đọc note, Back hợp lệ còn draft (11 RED) | Token/TTL/result membership trước read/cleanup, dọn đúng draft trên valid Back; GREEN 6 regression |
| System từ Operator giữ parent sau mọi màn con | 6 child round-trip và 1 invalid guide origin sai (7 RED) | Carry closed origin qua guide/provider details/refresh; GREEN 3 regression |
| Mẫu handler dưới 1s chứng minh mọi nút mượt trên thiết bị | Sample menu 306.038–512.953ms không gồm click-to-screen hoặc pre-handler/client | Chưa chứng minh; ghi Owner-deferred để đo tương quan, không thay routing/engine theo suy đoán |

Các trạng thái trên là bằng chứng fixture/source của batch; CI, merge, deploy và live được ghi riêng trong báo cáo closure.

## Ranh giới Product Video/SubDub trong batch UI Telegram — 09/10/2026

- Batch callback/UI đang tiếp tục trong `TELEGRAM_SMALL_FLOW_AUDIT_CHECKLIST_20261006.md`; đây không phải thay đổi chức năng hoặc engine Product Video/SubDub.
- Diff local có thay đổi trong `bot.py` ở các nhánh UI/callback và các test/CI/tài liệu; không có module service/provider/worker/engine. Không suy từ test điều hướng rằng engine hoặc mọi terminal nghiệp vụ đã được kiểm thử.
- Owner loại S12.35.106 (áp dụng lựa chọn tỉ lệ vào prompt pack Image Story) khỏi batch; không giữ thay đổi đầu ra prompt. Vì vậy bảng so sánh chức năng Product Video/SubDub phía trên không được cập nhật thành “đã sửa” bởi đợt UI này.
- Trạng thái cập nhật 09/10/2026 04:32 +07: sau rebase lên main `96dd9020…`, regression chuẩn-library chạy lại `Ran 53 tests in 25.490s — OK`; một lệnh mở rộng không import được `tests.test_core` vì local thiếu `fastapi`, và Voice Settings thiếu `pytest`, nên hai cổng đó chờ CI. Full `bot.py` local compile vẫn `NOT_VERIFIED` sau lần chạy hơn 6 phút không có output. Main/VPS hiện cùng `96dd90201a89465555871276cf687fdebfff8cb0`; batch UI chưa push/PR/merge/deploy. Chi tiết A7 và các giới hạn Telegram-client nằm trong checklist và báo cáo closure.

## Product Video: đối chiếu kỳ vọng test lịch sử - 02/11/2026

| Kỳ vọng lịch sử | Contract source đã được chấp nhận | Bằng chứng sửa test |
|---|---|---|
| Storyboard nhận mọi tier trong catalog chung | Chỉ 400/800, theo PR #1445 | Giữ 10 input: 2 hợp lệ xác nhận được, 8 không hợp lệ bị chặn trước thay đổi selection/invoice |
| `multi_scene_film` luôn bị khóa upgrade | Đã mở riêng sản phẩm này theo PR #1455; `video_long` vẫn khóa | 10 quality case và menu-to-status kiểm tra confirm/idempotency; thêm negative confirm cho `video_long` |

Ma trận đầy đủ đạt 148/148 offline; đây không phải bằng chứng output/provider/delivery live. Không sửa runtime hoặc mở lại sản phẩm/lane đã khóa trong batch test này.

## Product Video: catalog/callback S01 - 03/11/2026

| Kỳ vọng test cũ | Contract được đối chiếu | Cách kiểm chứng |
|---|---|---|
| Self-shot dùng V2V và Storyboard có 10 tier | Self-shot video nguồn -> keyframe I2V; Storyboard chỉ 400/800 | Giữ các case phủ định tier không hỗ trợ và source/route riêng từng sản phẩm |
| Tier400 giá80 Xu, Film/Local bị khóa | Bảng giá hiện hữu371 Xu; Film/Local bật, video_long vẫn khóa | Sửa test, không thay đổi runtime/giá/ví; 122 case đầy đủ |
| Test từ chối không lưu tier là đủ dù handler gặp lỗi bất kỳ | Phải chứng minh đúng lỗi quality_tier_not_supported và đúng màn phục hồi | Fixture không nuốt lỗi; DB bị chặn; supported500 lưu invoice và render đúng một lần |

Kết quả gộp với 148 regression:270/270 offline, không deselection. Không suy từ kết quả này rằng mọi sản phẩm đã live-pass.

## Product Video reference fixture S04 - 03/11/2026

- Kỳ vọng cũ cho fake HTTP tạo task dù thiếu authority không còn hợp lệ dưới chốt chi phí hiện tại. Fixture mới kiểm poll/cleanup từ task đã có, chặn gửi mới trước HTTP và TTL thực; không tuyên bố test này chứng minh đường gửi trả phí hoặc ambiguous-submit live. Giữ phạm vi integration chưa được nghiệm thu trong report, không nới guard.

## Product Video S02 - 03/11/2026

- Fixture Storyboard cũ dùng provider/model giả và thời lượng5s; positive hiện dùng hai binding đã chấp nhận400/800,8s mỗi cảnh/16s tổng, vẫn chặn model/endpoint chưa chứng minh. Fixture worker không lấy nhầm lời gọi resolver của sản phẩm trước. Engine matrix32 case và comparator gộp82 case đều đạt; không sửa production engine.

## Product Video S03 - 03/11/2026

- Test cũ yêu cầu Logo/Summary trước Quality và tier200 chỉ1 cảnh; contract hiện tại Add-on/Review trước Quality, AI Real nhận tier200 cho2 cảnh, Self-shot không nhận200. Sửa đúng test; giữ snapshot hóa đơn lịch sử khi migrate, chặn9999 thay vì chặn tier hợp lệ. 37/37 cùng comparator đạt, chưa phải Telegram live.

## B14: kế hoạch cảnh không phải định danh Storyboard - 03/11/2026

- Trước sửa: có `b14_storyboard_plan` là đủ để áp Storyboard, dù product là Trend/AI Prompt. Offline đã thấy asset pack bị đổi sang Storyboard và thiếu panel. Sau sửa được duyệt: product rõ ràng có ưu tiên; chỉ dùng suy luận plan/flow-kind cho phiên không có product_id. Giữ nguyên contract và giá Storyboard thật/cũ, không refactor engine; 393 regression đạt, chưa triển khai production.
