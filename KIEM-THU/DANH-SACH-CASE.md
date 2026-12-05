# Danh sách case Product Video và Public Landing

## RT-WARM-RECOVERY-20261206 — cùng SPEC RT-AUDIO-CLARITY

Phiên `PHIEN-RT-WARM-RECOVERY-20261206.md`; master Web#675/Bot#1479.

| Case | Mức | Điều kiện đạt | Bằng chứng |
|---|---|---|---|
| WARM-01 | Nặng | Sau học affinity, preferred fail; Edge0,6s trả audio thật của stub, không timeout0,4s | Real wait_for RED1 → GREEN |
| WARM-02 | Nặng | Cold/unknown/int/list affinity không bypass cap | Bốn ca real timer |
| WARM-03 | Nặng | Legacy/dict subclass/vault/kwargs/cancel/noaudio không đổi | Bộ31ca + comparator |
| WARM-04 | Nặng | Không đổi provider/model/thứ tự, không lặp hoặc race | recovery calls đúng, whole-Bot inverse |
| WARM-05 | Chặn bán hàng | Exact CI, bot-only workers=false, runtime/source/health khớp rồi installed LIVE | Chưa deploy/LIVE; không tick từ unit |

START-03 trong mục cũ được làm rõ: preferred failure nay giữ full ngân sách
fallback; case5 không còn yêu cầu cold cap áp lại cho warm recovery.

## RT-TTS-START-DEADLINE-20261205 — cùng SPEC RT-AUDIO-CLARITY

Phiên `PHIEN-RT-TTS-START-DEADLINE-20261205.md`; tracker master Web#675,
Bot#1479. Đây là sửa deadline realtime được duyệt, không thu hẹp original AC.

| Case | Mức | Điều kiện đạt | Bằng chứng |
|---|---|---|---|
| START-01 | Nặng | Scoped cold giữ đúng thứ tự/kwargs/status, budget 0,8/0,4/0,4/0,4/1,5s | Focused test1 |
| START-02 | Nặng | None/dict subclass/Custom Vault giữ budgets/calls/kwargs cũ | Focused test2–3 |
| START-03 | Nặng | Preferred giữ full budget/revision mới; lỗi thì fallback không trùng, fail trả empty | Focused test4–5 |
| START-04 | Nặng | Cancel propagate, không fallback hoặc giả audio PASS | Focused test6 + independent real Task/wait_for |
| START-05 | Nặng | Toàn Bot ngoài đúng khối thêm không đổi; route/model/auth/ENV/ví/batch engine giữ nguyên | Whole-source inverse Git LF, compile/AST, 65 regression |
| START-06 | Chặn bán hàng | Exact-head CI, scoped bot-only deployment và runtime/source/health phải khớp trước live | Chưa ship lúc ghi, không tick từ unit |
| START-07 | Chặn bán hàng | Sau delivery đo real foreign video, cold TTS/queue và actual output; không nhận whole goal từ deadline | Chưa đo candidate live; audio queue/original AC còn mở |

## RT-TTS-AFFINITY-20261204 — cùng SPEC RT-AUDIO-CLARITY

Phiên `PHIEN-RT-TTS-AFFINITY-20261204.md`; tracker Bot#1479/Web#675.

| Case | Mức | Điều kiện đạt | Bằng chứng |
|---|---|---|---|
| AFFINITY-01 | Nặng | Route thật: đoạn sau cùng phiên chỉ gọi backend vừa thành công; lỗi thì canonical fallback mỗi candidate tối đa1lần | session_affinity tests |
| AFFINITY-02 | Nặng | Actor/session và từng trường voiceID/provider/language/gender/speed không chia sẻ preference | session_affinity + preference_safety |
| AFFINITY-03 | Nặng | Custom bypass2seam; legacyJSON/WS/no-scope/kwargs primitive giữ hành vi | preference_safety + existing regression |
| AFFINITY-04 | Nặng | Cancel không fallback; lỗi cũ không xóa thành công mới cùng/khác backend; cache hỏng vẫn synthesis | event-controlled safety tests |
| AFFINITY-05 | Vừa | TTL/LRU hữu hạn, expired/evicted reference không chạm entry mới | actualcache + generic7tests |
| AFFINITY-06 | Nặng | Provider/voicekwargs/timeout/auth/schema/ví/batchengine ngoài allowlist không đổi | source comparator + regression |
| AFFINITY-07 | Chặn bán hàng | Exact-headCI/deploy/runtime rồi test video ngoại ngữ thật có output, không4410/backlog; original acceptance không bị thu hẹp | CHƯA LIVE, không tick từ unit/HTTP200 |

## RT-TTS-ATTEMPT-20261203 — cùng SPEC RT-AUDIO-CLARITY

Phiên `PHIEN-RT-TTS-ATTEMPT-20261203.md`, Bot #1479/Web #675.

| Case | Mức | Điều kiện đạt | Bằng chứng |
| --- | --- | --- | --- |
| RT-TTS-ATTEMPT-01 | Vừa | Một event cho mỗi attempt thực; outcome hữu hạn, thời gian hợp lệ; không log nhánh chưa chạy | Focused tests 01–03 |
| RT-TTS-ATTEMPT-02 | Nặng | Cancel vẫn propagate, không fallback tiếp; logger lỗi không đổi kết quả; không lộ synthetic sensitive markers | Tests 04–06 |
| RT-TTS-ATTEMPT-03 | Nặng | Custom Vault chỉ ba candidate, kwargs giữ nguyên; noop không gọi; clock lỗi không giả elapsed 0 | Tests 07–09 |
| RT-TTS-ATTEMPT-04 | Nặng | Bỏ riêng instrumentation khôi phục AST và toàn bộ text ngoài hàm; CI/runtime/live phải xác minh riêng | Scope comparator + release evidence, chưa LIVE PASS |

## RT-TTS-BACKEND-20261203 — cùng SPEC RT-AUDIO-CLARITY

Phiên: `PHIEN-RT-TTS-BACKEND-20261203.md`; Bot#1479, master Web#675.

| Case | Mức | Điều kiện đạt | Bằng chứng |
| --- | --- | --- | --- |
| RT-TTS-BACKEND-01 | Vừa | 5 nhãn canonical hợp lệ được log đúng một lần; raw detail/text/voice/ID không xuất hiện; kwargs/audio/provider/duration không đổi | 5 parameter cases trong focused suite |
| RT-TTS-BACKEND-02 | Vừa | Nhãn lạ/adversarial, dict, failed tuple dùng unknown; giữ lỗi/kết quả cũ | 5 parameter/shape cases |
| RT-TTS-BACKEND-03 | Nặng | Logger lỗi không làm TTS thành công bị fail; noop/voice invalid không gọi primitive | 2 preservation cases |
| RT-TTS-BACKEND-04 | Nặng | CI exact-head và runtime đúng revision trước khi xem aggregate live; không suy nhãn từ codec hoặc tổng thời gian | Chưa chạy live; chỉ đọc finite label/count sau release, không log thô |

## RT-CONTEXT-BOT-20261203 — Issue1479, cùng RT-AUDIO-CLARITY

Phiên READY: `PHIEN-RT-CONTEXT-20261203.md`; chỉ realtime consumer,
không chạy các case Multi/Smart khóa trong phần lịch sử bên dưới.

| Case | Mức | Điều kiện đạt | Bằng chứng |
|---|---|---|---|
| CTX-B1 | nặng | OptionalNone legacy;max3turn/strictstring/1..4000; context guard trước ASR | typed request +guard tests |
| CTX-B2 | nặng | Raw context được HMAC bảo vệ cả reconstruction;tamper từ chối | real verifier tests |
| CTX-B3 | nặng | Canonical DeepL text[]=current/context=prior; finite failure,no fallback/coldimport | context binding +17migrated |
| CTX-B4 | nặng | No-speech không resolve/call provider/TTS;version1 context-only | no-speech/earlyevents tests |
| CTX-B5 | nặng | ActualTCP5/HMAC5/context latest3/TTSoverlap/commit ACK exactly-once | master checkpoint7363319643;not LIVE |

Nguồn gốc duy nhất cho acceptance live. Sửa case tại file này trước khi tạo/sửa Issue.

## SubDub realtime no-speech — 02/12/2026

| ID | Bước kiểm thử | PASS bắt buộc / giới hạn |
|---|---|---|
| `RT-NOSPEECH-01` | Chạy hai file `test_p0_realtime_asr_no_speech.py` và `test_p0_realtime_no_speech_stream.py`, dùng adapter thật và chỉ thay primitive ngoài. | Đúng kết quả canonical Deepgram không có lời nói kết thúc đoạn rỗng; lời tiếp theo vẫn nhận được; lỗi thật/rỗng không rõ nguyên nhân vẫn là lỗi. Không gọi provider dịch/TTS khi rỗng. Đã đo RED4/13 rồi GREEN17/0. |
| `RT-NOSPEECH-LIVE-01` | Sau đúng CI/merge/Bot-only deploy/runtime: một lượt NASA14793 có marker mới, EN→VI, không lặp nguồn; dừng ở lỗi đầu tiên hoặc nguồn hết cộng tối đa 15 giây. | Nguồn đi qua khoảng không có lời nói, sau đó nhận lời thật tiếp theo; lưu output/Stop/export và giới hạn. Chưa chạy; không dùng test offline để đóng goal chất lượng/latency/LIVE-A/B/C/D. |

Phiên kiểm riêng:
[TESTER-RT-STOP-NOSPEECH-20261202](PHIEN-RT-STOP-NOSPEECH-20261202.md).

## SubDub realtime early events — 01/12/2026

| ID | Bước kiểm thử | PASS bắt buộc / giới hạn |
|---|---|---|
| `RT-EARLY-01` | Offline: `python -m pytest -q tests/test_p0_realtime_early_events.py tests/test_p0_realtime_stage_timing.py`. | Chặn TTS nhưng nhận source/dịch; hủy ASGI dừng TTS; lỗi adapter không có completion; HMAC/actor/voice denial trước provider; JSON mặc định không đổi. Không gọi provider thật. |
| `RT-EARLY-LIVE-01` | Chỉ sau Bot + Web đã tích hợp/deploy đúng SHA: mở NASA14793 đã duyệt, một phiên có giới hạn; ghi nguồn, captions, tiếng Việt nghe được, render/playback timestamps và Stop. | Chưa chạy. Không dùng unit tests/HTTP200 để đóng quality/latency/export/stability tại Web issue675. Không replay trả phí nếu chưa có authority. |

## Telegram small-flow route checks

| ID | Mục đích | Flow khóa | PASS bắt buộc |
|---|---|---|---|
| `UI-HOME-PENDING-01` | Menu ReplyKeyboard không bị AutoPost lưu nhầm thành nội dung | Test account đang ở màn chờ nhập nội dung AutoPost → nhấn lần lượt `🏠 TOAN AAS MENU` và `🛸 MENU DỊCH VỤ TOAN AAS` | Mỗi nhãn mở `/start` menu; không lưu chính nhãn Menu làm nội dung/draft, không tạo job, gọi provider hay trừ Xu; AutoPost text handler cho nội dung thường giữ nguyên. Chỉ chạy với test account/staging, không dùng draft khách thật. |
| `UI-CB-LATENCY-01` | Phân biệt thời gian guard, handler và render-helper | Sau deploy được duyệt, bấm một vòng menu-only `/start` → `Tạo video AI` → `Quay lại`; không xác nhận/tạo job | Ghi giờ bấm thiết bị + múi giờ; log có prefix/handler tĩnh, từng guard, handler, `safe_edit_query_message` và outcome; không có user/chat/message ID, callback data, text hay exception detail. Không suy ra thời gian render trên thiết bị từ log server. |
| `UI-ADMIN-TAX-BACK-02` | Màn thuế trở lại đúng module cha | Admin → Tài chính → Thuế/VAT/TNDN → từng màn chỉ đọc/hướng dẫn, báo cáo GTGT/TNDN → Quay lại. Không bật/tắt thuế, gửi lệnh hay xuất file. | Back từ màn con/report trở về Thuế/VAT/TNDN; một ACK mỗi callback; fixture không đọc report production hoặc ghi cấu hình. |
| `UI-PACKAGE-CATALOG-ROUNDTRIP-02` | Gói/Combo và Đơn lớn giữ Catalog/Tài khoản | Bảng giá → Catalog/Tổng giá → Gói/Combo → nhóm → chi tiết → Đơn lớn → Back → chi tiết → nhóm → Gói/Combo → trang mở đầu; lặp từ Tài khoản. Không mua/xác nhận đơn. | Mỗi Back về đúng màn đã phát nút; callback ≤64 byte; group/detail và Catalog/Tài khoản phục hồi cùng control set. |
| `UI-TICKET-DETAIL-ID-GUARD-02` | Payload ID lỗi không crash hoặc xóa pending | Fixture đã đăng ký handler: customer pv/admin av với ID thiếu/rỗng/âm/Unicode/số ngoài int64; kiểm lại ID hợp lệ và ticket khác actor. Không chạy trên ticket khách thật. | ID lỗi một alert, không read/write ticket, không render, actor/foreign pending nguyên trạng; ticket không thuộc actor chỉ có recovery, không lộ nội dung; valid routes giữ Back và một ACK. |
| `UI-ACCOUNT-BACK-LATENCY-02` | Khớp số đo Account Back với server | Sau batch deploy: menu-only `/start` → Tài khoản → Quay lại, ghi HH:MM:SS +07 và thời gian spinner/screen riêng. | Back đúng Main; chỉ kết luận độ trễ khi có số đo client khớp anonymous server event. Chưa khớp thì A7 còn mở, không suy ra nguyên nhân mạng/thiết bị/VPS. |
| `UI-CB-ID-ADMISSION-03` | Callback stale/malformed không crash hoặc ACK trùng | Fixture registered-handler: Ticket status/list/summary/action, Archive view/file và Vault use/approve với Unicode, `9223372036854775808` và số 20 chữ số; sau đó thử ID hợp lệ `441`. | ID lỗi đúng một alert, zero getter/Vault/file/pending side effect; ID hợp lệ giữ một ACK và nhánh cũ. Không gọi production DB/provider/wallet/engine/Telegram thật. |
| `UI-DOC-CONFIRM-ACK-01` | Xác nhận Document Tools không giữ spinner vì đọc ngôn ngữ trước ACK | Fixture registered-handler: mở Document Tools → thêm đủ file → bấm `Xác nhận`; lặp với chưa đủ file. Không xử lý/gửi file thật. | Với đủ file, ACK xảy ra trước lookup ngôn ngữ rồi mới render màn xác nhận; với thiếu file có đúng một alert ACK. Không đọc DB production, xử lý file, gọi provider, trừ Xu hoặc đổi pending ngoài fixture. |
| `UI-ADMIN-FINANCE-GUIDE-01` | Nhãn Finance không hứa chạy giao dịch/xuất file khi chỉ mở hướng dẫn | Tài khoản staging admin → Admin → Tài chính → Hướng dẫn thêm chi phí → Quay lại; mở Hướng dẫn xuất báo cáo → Hướng dẫn tháng/năm → Quay lại. Không gửi lệnh được hiển thị. | Các trang ghi rõ đây là hướng dẫn, lệnh đúng `/expense_add ...` hoặc `/finance_export <kỳ>`; Back về đúng Tài chính; không có khoản chi mới, tệp CSV gửi ra, Xu/wallet thay đổi hoặc job/provider call. User thường không được mở callback Finance. |
| `UI-ADMIN-QUEUE-GUIDE-01` | Nhãn Freeze tools khớp với trang hướng dẫn chỉ đọc | Tài khoản staging admin → Admin → Queue / Freeze → `📚 Hướng dẫn Freeze / Queue` → Quay lại. Không chạy lệnh trong trang. | Trang liệt kê lệnh nhưng ghi rõ không thao tác trực tiếp từ nút; Back về đúng Queue; không freeze/unfreeze/refund, thay đổi ví/DB, gọi provider hay tạo job. |
| `UI-SELFSHOT-STALE-ACK-01` | Nút SS2/SS3 cũ ngừng spinner và mở màn khôi phục | Với tài khoản test, lưu màn intro SS2/SS3 rồi mở draft sản phẩm Video khác; nhấn `Gửi video nguồn` trên tin SS2/SS3 cũ. Không confirm/tạo job. | Spinner được ACK trước khi Hub Video tự quay được render; draft sản phẩm đang mở giữ nguyên; không nhận source mới, không tạo job/provider/charge; Menu Video ở Hub hoạt động. Đo thời gian client riêng, không suy ra từ log server. |
| `UI-ADMIN-MANUAL-COMMAND-GUIDES-01` | Phân biệt hướng dẫn lệnh với thao tác thực thi | Admin → Queue/Freeze/Maintenance/Provider → nút `Hướng dẫn…` → `Xem lệnh cần chạy` → Quay lại/Hủy. Không gửi slash-command được hiển thị. | Nhãn và tiêu đề thể hiện hướng dẫn thủ công; lệnh đúng; Back/Hủy giữ menu cha; không thực thi freeze/unfreeze/refund/maintenance/clear lock, không tạo job/provider/charge. |
| `UI-ADMIN-SMOKE-BACK-01` | Back giữ menu cha qua hướng dẫn Smoke Test | Admin → Provider/Worker → Smoke Test → từng hướng dẫn ShopAIKey/TTS/Image/Video/FFmpeg/Comfy/Providers/Sales Ready → Back → Back. Không gửi lệnh test thật. | Back thứ nhất về Smoke Test cùng context; Back thứ hai về Provider/Worker. Bấm cũ/context sai dừng an toàn; user thường bị chặn. Không test provider, tạo job hay trừ Xu. |
| `UI-PROFILE-CREDIT-GUIDE-BACK-01` | Hướng dẫn Xu mở từ Tài khoản quay lại Tài khoản | Menu → Tài khoản → Hướng dẫn Xu → Back; sau đó Hướng dẫn tổng → Xu → Back. Không nạp/mua/chạy job. | Nhánh Tài khoản trở lại đúng Tài khoản; nhánh hướng dẫn chung giữ Back về Hướng dẫn tổng. Callback malformed bị chặn; không đổi giá, ví, giao dịch, provider hay tạo job. |
| `UI-PROFILE-PRICING-BACK-01` | Bảng giá/Thành viên giữ ngữ cảnh Tài khoản | Tài khoản → Bảng giá → Catalog → Chi tiết → Back → Back → Back; Tài khoản → Thành viên → Ngày sinh → Back → Back. Không nạp/mua/nhập ngày sinh. | Back trả đúng Catalog/Bảng giá/Tài khoản hoặc Thành viên/Tài khoản; Thành viên mở từ Catalog quay về Catalog. Home giữ Menu chính, giá/đơn/ví/gói không đổi; nút context sai dừng an toàn. |
| `UI-PROFILE-LANGUAGE-BACK-01` | Picker Ngôn ngữ giữ ngữ cảnh Tài khoản | Tài khoản → Ngôn ngữ → Back; mở lại → chọn ngôn ngữ → Tài khoản. Với test account, khôi phục lựa chọn cũ khi xong. | Back không đổi lựa chọn; chọn ngôn ngữ ghi đúng một lần và trả về Tài khoản trong ngôn ngữ mới. Luồng `/language`/nút cũ vẫn về Main; context sai bị chặn, Home giữ Main; giá/ví/job/provider không đổi. |
| `UI-PROFILE-SUPPORT-READ-BACK-01` | Support và màn đọc giữ ngữ cảnh Tài khoản | Tài khoản → Support → liên hệ admin/CSKH tự động/Premium/Bot/Tư vấn → Back; Bot/Tư vấn → từng chi tiết → Back → Back. Không gửi tin, tạo ticket/lead hay nhấn My Tickets trong case này. | Hub có Back Tài khoản và Home; màn con về đúng cha rồi hub vẫn có Back Tài khoản. Context sai dừng an toàn. Các đường nhập/ticket giữ nguyên cho spec phụ thuộc, không coi case này là toàn bộ Support đã hoàn tất. |
| `UI-PROFILE-SUPPORT-PENDING-BACK-01` | Ticket/Lead giữ Back Tài khoản qua pending | Staging test account: Tài khoản → Support → Ticket hoặc Premium/Bot/Tư vấn form → Back; Ticket nhập ngắn để retry → Back. Chỉ gửi nội dung thành công nếu staging được duyệt, không dùng production trong case tự động. | Pending `back_to` giữ đúng cha và origin; retry không tạo ticket; Back hủy pending đúng user; sau fixture-only submit pending được xóa, result Support Back giữ Tài khoản. Nội dung/phân loại/create/notify giữ nguyên; My Tickets/view/reply/attachment kiểm riêng. |
| `UI-CUSTOMER-TICKET-STALE-ACK-01` | Nút khách trên ticket cũ báo an toàn đúng một lần | Fixture/staging: bàn phím Ticket detail → Reply/Done/Attach trên ID đã xóa hoặc ticket người khác; kiểm ID malformed bằng fixture. Không đánh dấu ticket khách thật hay gửi tin. | Một alert, không generic error; mỗi ID thật được lookup với đúng actor, malformed không lookup; không pending/update/write cho missing/unowned. Ticket hợp lệ giữ hành vi cũ và một ACK. |
| `UI-PROFILE-OWNED-TICKETS-BACK-01` | My Tickets/detail/form/result giữ đúng cha | Fixture/staging: Tài khoản → Support → My Tickets → detail → Reply/Attach → Back; result View → Back; Done → Back. Hoàn thành gửi/đính kèm/Done chỉ trong staging với ticket test. | List detail Back về list; result detail Back về result bằng đọc owned ticket, không submit lại. Retry/completion giữ context, owner khác/context sai không hủy pending hay sửa dữ liệu. Legacy/Admin và Home giữ nguyên, payload <=64 bytes. |
| `UI-PROFILE-TOPUP-SELECTOR-BACK-01` | Nạp Xu mở từ Tài khoản quay lại Tài khoản | Tài khoản → Nạp Xu → Back. Chỉ mở màn chọn và Back, không nhấn mệnh giá hay nạp thủ công/tạo đơn. | Back về Tài khoản; Home giữ Main; tất cả callback mệnh giá/manual và ID actor giữ nguyên. Generic selector vẫn Back Pricing; context sai không cleanup/read/render. Không gọi payment API, tạo đơn hay đổi ví. |
| `UI-PRICING-TOPUP-BACK-01` | Nạp Xu mở từ Pricing quay lại đúng trang đã mở | Pricing main/Ưu đãi/guide mã ưu đãi/chi tiết Video/Hình ảnh, locale Catalog fallback, `/vip_services` → Xu → Nạp Xu → Back, và `/pricing_xu` → Nạp Xu → Back; thử cả Pricing mở từ Tài khoản. Chỉ mở trang chọn, không nhấn mệnh giá/manual hay tạo đơn. | Back về chính trang phát nút, giữ origin Tài khoản nếu có; Home về Main; mệnh giá/manual/actor không đổi. Không gọi payment API/provider, tạo đơn/job hay đổi ví. |

## Product Video Strategy V2 — correction gate đang mở

| ID | Mục đích | Flow khóa | PASS bắt buộc |
|---|---|---|---|
| `PV2-S04G1` | Đóng live RED job #26 trước matrix | Video AI chân thật manual -> Add-on -> Review -> tier 400 -> Invoice -> Confirm -> Status | strict Add-on chỉ `transitions`; `partial_addons=0`; MP4 2 cảnh 9:16/16s; receipt; report sau MP4; 0 Xu; callback trùng không gửi lại |

Runbook duy nhất: `KIEM-THU/runbooks/PV2-SPEC04G1-addon-report-rerun.md`.
Case correction này không thay thế representative phức tạp `PV2-R02`.

## 8 representative rows — lane phức tạp nhất mỗi product

Tất cả dùng tier `400` / `80 Xu/cảnh`; 7 row dùng 2 cảnh, riêng Kịch bản ->
Video dùng đúng 5 cảnh. Manual/direct-input không phải representative.

| ID | Product / lane khóa | Kịch bản khóa | Add-on khóa | PASS bắt buộc |
|---|---|---|---|---|
| `PV2-R01` | Video theo trend / `vtrend|video_upload` | Phân tích clip remote-work thành trend ly tái sử dụng: mở xe cà phê điện -> phục vụ sinh viên | phụ đề nguồn + chuyển cảnh | 2 cảnh, đúng trend owner, MP4/receipt/report/0 Xu |
| `PV2-R02` | Video AI chân thật / `vid3|mode|image_video` | Giữ đồng hồ mặt xanh nhất quán từ bàn lắp ráp -> hero shot nền tối | lồng tiếng mặc định + phụ đề nguồn | 2 ảnh map đúng cảnh, 2 clip, MP4/receipt/report/0 Xu |
| `PV2-R03` | Kịch bản -> Video / `vproduct|script_upload` | File 5 cảnh trà sen Tây Hồ: hái, tách gạo, ướp, pha, mời khách | voice + phụ đề + nhạc | giữ nguyên script, đúng 5 cảnh, MP4/receipt/report/0 Xu |
| `PV2-R04` | Ghép ảnh thành video / `framevideo|source|ai` | Tạo 2 ảnh ví da nâu nhất quán: khâu tại bàn -> ảnh thành phẩm | chữ + chuyển cảnh | 2 source-image tasks, Frame engine, MP4/receipt/report/0 Xu |
| `PV2-R05A` | Tự quay & đổi cảnh AI / `vproduct|selfshot_product|scene_change` | Giữ người thật và động tác gõ máy; đổi văn phòng thành rooftop cafe | âm thanh gốc + watermark | đúng source SHA `784FBE5B...`, 2 cảnh, identity/audio/receipt/report/0 Xu |
| `PV2-R05B` | Tự quay & biến đổi điện ảnh / `vproduct|selfshot_product|cinematic` | Giữ diễn xuất review; đổi trang phục, ánh sáng và thế giới từ studio sang neon cinema | âm thanh gốc + cinematic effects | đúng source SHA `3A53DA94...`, one-take contract, artifact/receipt/report/0 Xu |
| `PV2-R06` | Storyboard / `vstory|ai` | Robot trắng-xanh gieo hạt trên mái -> đứng cạnh mầm phát sáng lúc bình minh | phụ đề nguồn + chuyển cảnh | 2 source-image tasks/map, MP4/receipt/report/0 Xu |
| `PV2-R08` | Ý tưởng video / `videoidea|explore` | Phát triển ý tưởng xe cà phê điện: tới cổng trường -> barista phục vụ sinh viên | phụ đề nguồn | handoff đúng product, 2 cảnh, MP4/receipt/report/0 Xu |

## 9 quality-only rows — phân cho route tương thích

Tier `400` đã được 8 representative rows bao phủ. Mỗi row dưới đây dùng đúng 1
cảnh, không tạo job tier `400` riêng và không dồn quality coverage vào AI Real.

| ID | Tier | Product / lane khóa | Kịch bản khóa | PASS bắt buộc |
|---|---:|---|---|---|
| `PV2-Q200` | 200 | Ghép ảnh / uploaded image | Animate ảnh hero đồng hồ mặt xanh với camera move nhẹ | exact tier, 1 cảnh, artifact/receipt/report/0 Xu |
| `PV2-Q300` | 300 | Trend / latest catalog | Trend sân vườn năng lượng mặt trời kết thúc khi đèn bật | exact tier + audio, artifact/receipt/report/0 Xu |
| `PV2-Q500` | 500 | Trend / search | Gấp diều giấy sáng màu và reveal diều bay trên đê | exact tier, artifact/receipt/report/0 Xu |
| `PV2-Q600` | 600 | Ý tưởng video / explore | Xếp bộ trà gốm và rót trà bên cửa sổ mưa, âm thanh đồng bộ | exact tier + audio, artifact/receipt/report/0 Xu |
| `PV2-Q700` | 700 | Tự quay & đổi cảnh AI | Giữ người gõ máy qua chuyển đổi liên tục văn phòng -> rooftop hoàng hôn | exact tier + source audio, artifact/receipt/report/0 Xu |
| `PV2-Q800` | 800 | Tự quay & biến đổi điện ảnh | Biến review liên tục thành phòng lab nước hoa cao cấp | exact tier + audio, artifact/receipt/report/0 Xu |
| `PV2-Q1000` | 1000 | Video AI chân thật / prompt video | Vũ công khởi động trước gương rồi xoay dưới đèn sân khấu | exact tier, artifact/receipt/report/0 Xu |
| `PV2-Q1200` | 1200 | Video AI chân thật / image video | Từ ảnh đồng hồ bàn lắp ráp tạo camera move đa góc nhất quán | exact tier + source identity, artifact/receipt/report/0 Xu |
| `PV2-Q1500` | 1500 | Video AI chân thật / prompt video | Ga tàu mưa đêm, hai người gặp nhau dưới đồng hồ lớn | exact tier, artifact/receipt/report/0 Xu |

## Product/lane bị khóa hoặc hoãn

- `multi_scene_film` và `video_long`: loại khỏi chu kỳ. Không code, test provider,
  submit, deploy hoặc suy diễn PASS cho tới lệnh Owner mở Long Video.
- `video_local_edit`: sản phẩm đã khóa. Không sửa code/test/UI/route và không dùng
  làm quality probe.
- `videoedit|ai`: hoãn cùng Long Video.

## Bằng chứng bắt buộc cho mỗi paid row

- Case/scenario hoặc fixture hash riêng; không tái sử dụng idempotency key.
- REQUEST_ID, project, job và outbox đúng một lần.
- Scene outputs theo scene count khóa; final MP4 hash/bytes/codec/dimensions/duration.
- Audio stream + loudness khi row yêu cầu audio.
- Add-on requested/materialized/applied và `missing=[]`.
- Telegram video delivery message ID/file ID/file_unique_id.
- Customer report gửi sau receipt + settlement; lưu `delivery_report_message_id`
  và `delivery_report_sent=true`; không lộ provider/worker/job/SHA/manifest/JSON.
- `charged_xu=0`, transaction và credit-event count/max-ID delta 0.
- Duplicate callback không tạo job, delivery, settlement hoặc report thứ hai.

Canh lỗi riêng `PV2-R01`: provider-deferred job phải tôn trọng `next_poll_at`,
không tăng claim attempts trong cửa sổ chờ. Controlled fallback đã khóa scene 1
không được lan sang scene 2; scene index, scene marker và Key4U candidate phải cùng
khớp trước submit. ShopAIKey task identity cũ không được đổi nhãn thành Key4U task.

## Public Landing Motion

| ID | Viewport/chế độ | PASS bắt buộc |
|---|---|---|
| ML-01 | `1440×900`, normal | Hero semantic opacity `1` từ 10ms; settle ≤`8px/360ms`; reveal once; parallax ≤`10px`; CLS/long task/overflow/error `0` |
| ML-02 | `768×900`, normal | Presentation motion `0`; nội dung/CTA/form đủ; overflow/error `0` |
| ML-03 | `390×667`, normal | Presentation motion `0`; nội dung/CTA/form đủ; overflow/error `0` |
| ML-04 | `360×640`, normal | Presentation motion `0`; nội dung/CTA/form đủ; overflow/error `0` |
| ML-05 | `1440×900`, reduced | Animation/parallax `0`; nội dung hiện; pending/error `0` |
| ML-06 | `390×667`, reduced | Animation/parallax `0`; nội dung hiện; pending/error `0` |

Evidence nguồn: `D:/TOANAAS/TOAN_AAS_WEB_APP/evidence/motion-landing-toanaas-001/r1/candidate-io-green-run-1/` và `candidate-io-green-run-2/`. GitHub Tester tracker: `manhtoangreensky-wq/bot#884`.

## SubDub — thứ tự acceptance khóa

Fixture hai giọng cho cả hai case đầu: `C:/Users/toann/Downloads/test sub/2 giọng nam nữ.mp4`,
`4,284,017` bytes, SHA-256 `85C8793D197CF2782BB554D46282E82A83BCB062A0483E412A0CA1DA668F9F51`.

Fixture nhiều giọng cho case cuối: `C:/Users/toann/Downloads/test sub/test nhiều giọng.mp4`,
SHA-256 `83DE97B744B931E544B569E6E750F8415545F226461BD2E36CFB49225898AD3E`.

| ID | Lane | Thiết lập khóa | PASS bắt buộc | Canh lỗi cũ |
|---|---|---|---|---|
| SD-2S-01 | Phụ đề + Lồng tiếng | English; Tự động 2 giọng; numeric UI chỉ 2 layer cùng hàng; nhập gốc 40%, lồng 150%; không preset | Chỉ tự gửi MP4 rồi receipt; SRT/audio/sidecar nội bộ; mọi cue dịch/TTS giữ start-end gốc, đo source/target rate + duration thật, drift 0; đúng 2 labels; speaker 0 male/low, speaker 1 female/high từ UVR+PANNs vote độc lập; giá phụ đề + lồng tiếng + total; admin 0 Xu; wallet delta 0 | `empty_transcript`; Key4U first response unavailable; httpx sync-stream/AsyncClient; cue sau bị đẩy bởi audio trước; video bị kéo dài; auto SRT dư; backing music làm whole-window cast manual; filter cũ trả sai high/high; raw-frame fallback bị cấm; model/hash/license/onnxruntime thiếu; FAIL nếu >2 Key4U attempts; preset grid quay lại |
| SD-2S-02 | Lồng tiếng video | Cùng fixture; Tự động 2 giọng; cùng numeric UI; gốc 40%, lồng 150%; không preset | MP4 + receipt; đúng 2 labels/cast; dubbing list price >0; admin 0 Xu; wallet delta 0 | Lane combo PASS nhưng standalone hồi quy; audio UI khác combo |
| SD-MS-01 | Phụ đề + Lồng tiếng / Tự động nhiều giọng — same-job correction `#B4CB6D5FE8` | Chỉ fixture SHA `83DE97B...`; English; numeric gốc 40%, lồng 150%; runner v4 một lần; không gửi lại recovery command đã consumed; không upload/Confirm/job mới | Chính job giao MP4 v4 → receipt, file phụ 0; raw và effective acoustic đều `k=5`, word coverage `145/145`, registers `[high,low,low,high,low]`; cue cuối `126.005–126.505` là `high`; mỗi cue đúng một speaker, tập speaker cue bằng acoustic set, mỗi speaker giữ đúng một voice và đủ năm voice phân biệt; mọi word/cue giữ start-end, drift 0, full media duration; MP4 landscape giữ display ratio nguồn, rotation `0`; giá >0 nhưng admin 0 Xu; job/transaction/wallet delta 0 | FAIL nếu gửi lại MP4 v3 bốn speaker; active path gọi provider crosswalk/re-diarization hoặc nhận expected speaker count; strict word timeline thiếu/sai; private context/lane marker mất; legacy sidecar resume; model/hash/license/CPU sai; command cũ/lần hai; raw payload persist; SRT tự gửi; speaker thiếu cue TTS hoặc voice ID dùng lại; cue sau trễ; exact-two đổi |

### SubDub Auto multi — source/resource cases trước LIVE

| ID | Bằng chứng phải chạy | PASS bắt buộc |
|---|---|---|
| `SD-MS-L01` | Strict word timeline | Deepgram nondiarized word list nonempty; runtime malformed/zero-duration/duplicate bị reject; resource sanitation ghi đúng `48` upstream zero-duration rows đã drop; mọi retained word giữ index/start/end và được cue coverage đúng `1` lần |
| `SD-MS-L02` | Real fixed-vocal acoustic fixture | WeSpeaker model `26,534,127` bytes/SHA `9FEA6516...056A1` plus gender model `670,311` bytes/SHA `E98F8BC6...E252`, CPU-only; full fixed-vocal audit retains raw `k=5`; speech-only gender-constrained windows retain effective `k=5`, labels `[0,1,2,3,4]`, drop none, preserve `145/145` words, two `high` + three `low`, and mark cue cuối `126.005–126.505` là `high` |
| `SD-MS-L03` | Legacy sidecar force-fresh | Provider/crosswalk/underclustered sidecar hoặc bundle thiếu acoustic model/algorithm/media/timeline authority không được reuse và không được chuyển thẳng sang TTS |
| `SD-MS-L04` | Valid acoustic resume | Bundle acoustic đầy đủ, cùng source/timeline/model/algorithm được reuse với ASR call delta `0`; cue/voice/timing authority không đổi |
| `SD-MS-L05` | Final same-job CAS | Chỉ internal `b4cb6d5fe8a7bdfce507`, exact SHA/English/40/150/no-output/no-charge; attempt `3/2 -> 4/3` đúng một winner; attempt `5`, duplicate và concurrent loser đều no-op |
| `SD-MS-L06` | Consumed-v1 -> fixed-vocal-v2 rearm | Chính job đang `4/3`, backend/version v1, cả hai marker cũ true, pipeline pre-ASR/no-output/no-charge; exact v2 model/CPU preflight trước DB; thêm đúng một marker v2, giữ `4/3` và durable v1 đến inference; duplicate/mutation/concurrent loser no-op |
| `SD-MS-L07` | Exact PCM duration + one duration repair | Live state phải khớp chính job `#B4CB6D5FE8`: source exact `133.37542s`, integer input `134`, v2 marker true, durable historical aggregate `147` words/`4` labels/`151` annotations, mapped `0`, pre-translation/TTS/mux/artifact/no-charge. Acoustic helper phải truyền PCM-frame duration; thêm đúng một duration marker, giữ `4/3`; mọi mutation/duplicate no-op |
| `SD-MS-L08` | Strict-word Deepgram timeout + one ASR-timeout repair | Caller `134s` phải dùng timeout `300s` ở non-diarization strict-word branch và preserve `deepgram_timeout` xuyên adapter/ASR; manual default vẫn `60s`. Same-job repair chỉ nhận exact receipt `22:31:08`, v2+duration markers, ASR started, downstream/output/charge 0; thêm đúng một marker, giữ `4/3`, reset chỉ ASR; receipt mutation/duplicate no-op |
| `SD-MS-L09` | Private pipeline context + same-job source rehydrate | Bốn field `_pipeline_workspace`, `_pipeline_saved_source_path`, `_pipeline_source_bytes_override`, `_pipeline_source_content_type_override` còn nguyên qua prepare/translation và tới classifier/TTS/mux. `job_key` phải khớp stored Telegram `file_unique_id`; downloadable `file_id` phải được lưu riêng, nonempty và không được bằng unique ID. Exact size/MIME/SHA phải PASS trước atomic write và trước CAS. Existing wrong hash, unique-ID mismatch, conflicting/non-string ID, download hash mismatch, marker duplicate và CAS loser đều không ghi DB/không overwrite source |
| `SD-MS-L10` | Original acoustic source authority | Normalized H.264 copy vẫn dùng cho ASR/render; exact Auto Multi fixed-vocal PCM phải đọc original hash-locked source để tránh resample `44.1kHz→48kHz→44.1kHz` làm speaker-count instability. Exact original phải lặp `k=5`; non-Multi/exact-two vẫn dùng saved normalized path như cũ |
| `SD-MS-L11` | Duration-scaled acoustic budget + provider timing variance | Mọi direct Auto Multi source hợp lệ `0–300s` dùng budget từ measured PCM `max(300, ceil(duration×4))`, cap `1200s`; timeout ghi `acoustic_runtime_timeout`, cause `fixed_vocal_*` không bị đổi thành unknown. Hai strict timing-only variants cùng video (`145` words, `3` rows lệch tối đa `80ms`) đều phải map `37` units → `23` cues, đủ `5` speaker trên fixture; production không chứa job/SHA/expected-k branch |
| `SD-MS-L12` | Full original media duration | Acoustic PCM phải giải mã đủ duration ffprobe của selected original source, không được dừng ở last word/cue. Fixture: cue end `126.505s` phải không cắt media `133.37542s`; truncated PCM phải tái hiện fail và full PCM phải lặp PASS `k=5`. Non-Multi/exact-two không đổi |
| `SD-MS-L13` | Pending lane identity | Real `set_video_dubbing_pending()` phải giữ đồng thời `voice_kind=auto_speaker_gender`, `voice_selection_mode=auto_speaker`, `auto_speaker_lane=multi` và toàn private context. Sau pending, extractor phải vẫn chọn original/full duration; FAIL nếu rơi về normalized/non-Multi |
| `SD-MS-L14` | Generic five-speaker/gender authority, không fixture-specific | Speaker count vẫn lấy từ full fixed-vocal acoustic độc lập ASR; speech-only windows 1.5s/0.75s và base/shift/aggregate phải đồng thuận ≥0.95, mỗi cluster ≥2 windows. Gender-constrained partition và deterministic fallback chỉ xử lý spectral eigenspace suy biến, không hạ validation. Ma trận `k=3..8` phải đủ speaker, mỗi speaker một register/voice, mọi word giữ 100%; production không chứa job/SHA/duration/label/k fixture branch |
| `SD-MS-L15` | Artifact delivery lineage | Delivery-only legacy chỉ được dùng với artifact đã có đúng v4 five-speaker/gender/geometry proof. MP4 v3 bốn speaker của chính job phải bị chặn và không được gửi lại. Mọi mismatch fail-closed; cấm job mới, cấm SRT/audio/document companion; timeout/unknown send phải fail-closed để tránh gửi trùng |
| `SD-MS-L16` | Delivered-v3 → corrected-v4 same-job CAS | Chỉ row `#B4CB6D5FE8` delivered/admin-free, raw `5` nhưng effective/voice `4`, exact English/40/150 và restored source SHA/bytes mới được CAS một lần. Lưu message/receipt v3 làm superseded history, không xóa file cũ, clear chỉ active v3 output/acoustic proof, giữ cùng internal job và chạy full v4; duplicate/mutation/CAS loser no-op |

Mỗi MP4 phải đo SHA-256/bytes/duration/dimensions/codec và AAC loudness; job id
hoặc HTTP 200 không được tính PASS. Sửa case tại file này trước khi tạo/sửa
GitHub Issue.

Canh lỗi bổ sung cho `SD-MS-01` sau live 31/08/2026: recovery của cùng job chỉ
được có `1` progress message và edit message đó qua mọi stage; `2` terminal HTTP
`200 completed` rỗng phải đi tới attempt thứ `3`, nhưng không được có attempt thứ
`4`; correction chỉ thắng CAS đúng `1` lần, engine job count không tăng và
`charged_xu` luôn bằng `0`. Missing safety field, bất kỳ artifact/delivery path hoặc
message ID, hay response có nonzero raw `word_info` dù parser reject đều phải chặn
correction.

Legacy-only comparator: nếu failure xảy ra trước khi hai raw fields được deploy,
ordinary command vẫn phải bị chặn. Override chỉ PASS khi có literal
`--confirm-observability-gap`, cả hai fields cùng thiếu, mọi safety field explicit,
marker chưa dùng; partial raw evidence hoặc lần override thứ hai phải FAIL.
Literal legacy trên first recovery với raw evidence complete hoặc partial cũng phải
FAIL, không được chuyển thành ordinary recovery.
Parser evidence comparator: raw count may be stored only as an aggregate. Never
persist annotation text, speaker labels, timestamps, raw response or key. A `151`
raw / `5` canonical-label response with one singleton may filter exactly `1` weak
word only when weak total ≤`2` words and ≤`2%`, leaving `3–8` strong labels. Mapper
must still cover every cue; a cue whose only evidence is the filtered label must
FAIL. Two strong labels remain `speaker_count_out_of_range`; missing fields,
unbounded weak fraction and conflicting identity require distinct rejection.

Fixed-vocal comparator 05/09/2026 supersedes word/VAD-region speaker-count
authority for the active Auto Multi path. Speaker count is `3–8`, selected before
ASR word mapping from fixed vocal windows without hint. Four energy percentile
views must agree on `k`; the `47.5/50` core partition must match exactly after
numeric-label alignment. Model mutation/missing notice, `k>8`, unstable views,
missing word/speaker coverage, legacy sidecar or wrong-lane dispatch must fail
before TTS/mux/charge. Raw `k=5` is retained for audit, but effective voices are
the `4` clusters with dominant-overlap word support; centroid-only raw cluster 0
is non-speech and cannot create a voice. Production code contains no fixture hash
branch or hard-coded expected `k`.

Rearm comparator: PR #974 runtime v2 không được tự xóa hai marker v1 đã consumed.
Chỉ `scripts/recover_subdub_fixed_vocal_v2.py` sau exact deploy và fresh Owner
authorization được CAS cùng job một lần. FAIL nếu attempt tăng, marker cũ bị xóa,
backend/version đổi trước inference, ASR/TTS/artifact đã start, hoặc command cũ
được gửi lại.

Duration comparator: media/PCM duration là authority cho local fixed-vocal, không
được dùng integer ASR duration khi chênh quá `0.25s`. Case live đo `134.0` so với
`133.37542`, lệch `0.62458s`. Duration repair chỉ được mở sau v2 marker đã consumed
và đúng toàn bộ aggregate `147/4/151`, mapped `0`, no-output/no-charge; sai bất kỳ
field, downstream đã start, charged hoặc lần thứ hai phải FAIL trước CAS.

Timeout comparator: `deepgram_timeout` không phải no-speech/empty transcript và
không được kích hoạt Key4U/Gemini fallback. Strict-word branch phải forward timeout
duration-derived `300s`; manual request không truyền scope vẫn giữ `60s`. ASR-timeout
repair phải kiểm tra cùng transaction cả job và exact global provider receipt;
missing/stale/wrong provider/route/status/error/time/updated_by đều FAIL trước CAS.

Acoustic runtime comparator: không dùng timeout cố định cho workload tuyến tính
theo media duration. Với video ngắn, floor vẫn `300s`; với `133.37542s`, budget
phải là `534s`; với direct limit `300s`, cap là `1200s`. Timeout/cancellation
vẫn drain thread trước cleanup. Một failure `fixed_vocal_*` hoặc
`acoustic_runtime_timeout` phải được persist bằng mã bounded, không raw words,
timestamps, PCM, embedding hay provider payload.

Comparator UI bổ sung: `2` lane × `6` kiểu giọng (nữ mặc định, nam mặc định,
Kho voice, voice riêng, Auto 2, Auto multi) phải cùng callback
`videodub|audio_mix`, cùng ba callback màn chính và cùng numeric range.

Comparator cast bổ sung: exact fixture phải ghi `speaker_0=male/low`, vote
`7/8`, dominance `0.875`, evidence `21s`; `speaker_1=female/high`, vote `8/10`,
dominance `0.800`, evidence `27s`. Tổng evidence unique không vượt `48s` và
provider calls cho classifier bằng `0`. Một code path chỉ PASS nam/nữ nhưng
fail male/male hoặc female/female là forced pairing và phải FAIL case.

## Manual top-up QR — acceptance cases 04/09/2026

| ID | Bước kiểm thử | PASS bắt buộc |
|---|---|---|
| `TOPUP-MANUAL-01` | `/naptien` → `Nạp thủ công` → VND → 50k → ACB/VietQR | Có đúng một QR/hướng dẫn hiển thị `50.000đ`, Xu dự kiến và nội dung chuyển khoản; chọn mệnh giá không tạo `payos_orders` |
| `TOPUP-MANUAL-02` | Trên QR dạng **ảnh**, bấm `Tôi đã chuyển khoản / gửi bill` rồi gửi một ảnh bill | Click phải hiện prompt gửi bill, không hiện generic top-up error; sau ảnh bill có đúng một `pending_deposits` row ở `pending_admin_review`; credits và `manual_deposit` credit event dương vẫn `0`; admin nhận deposit id/card duyệt |
| `TOPUP-MANUAL-03` | Gửi lại cùng ảnh bill | Không tạo hàng thứ hai; trả `duplicate_file_unique_id`; không cộng Xu |
| `TOPUP-MANUAL-04` | Admin bấm Duyệt dự kiến rồi xác nhận một lần | Bước đầu chưa cộng; bước xác nhận đổi đúng deposit id sang `approved`, ghi `approved_xu/approved_by/approved_at` và tạo đúng một `manual_deposit` event |
| `TOPUP-MANUAL-05` | Admin bấm xác nhận lại hoặc xác nhận amount giả | Không tạo credit event thứ hai; hàng đã approved không bị duyệt lại |
| `TOPUP-MANUAL-06` | Admin từ chối deposit id=1 khi user có thêm deposit id=2 | id=1 `rejected`, id=2 vẫn pending, credits không đổi |

Các case trên phải chạy bằng SQLite tạm trước khi live. Không dùng ảnh bill giả
để tuyên bố tiền đã vào; chỉ Owner/admin đối soát giao dịch thật mới được duyệt.

## SubDub public + Auto Multi continuity — acceptance cases 07/09/2026

| ID | Bước kiểm thử | PASS bắt buộc |
|---|---|---|
| `SD-PUBLIC-ALL-01` | Dùng một user không phải admin đi vào từng lane SubDub | `subtitle_create`, `subtitle_translate`, `dub`, `subtitle_plus_dub` đều mở draft; sau đúng một final Confirm phải `allowed_public`, `effective_ready=true`, `blockers=[]`. Auto 2 và Auto Multi cùng hiện trong voice menu khi capacity true. |
| `SD-MS-CONT-01` | Hai job Auto Multi hợp lệ đến gần nhau; một người xuất hiện qua nhiều cảnh và có một gender-window outlier | Job sau chờ bounded, không fail `fixed_vocal_demix_busy` ở `5%`; processing budget bắt đầu sau khi lấy khóa. Cùng acoustic identity giữ một `high/low` register và một voice; outlier không đổi nữ thành nam; hai người cùng register vẫn là hai speaker/voice distinct. Identity candidate bị quorum/allocation từ chối tuyệt đối không được cho mượn register sang label của gender partition. |
| `SD-MS-CONT-02` | Cùng payload Auto Multi chạy qua account admin và account khách; ba acoustic view có boundary jitter phân tán | Sau gate/Confirm, cả hai account dùng chung ASR → local acoustic → translation executor. Nếu không cặp view nào đạt global `0.95`, per-window 2/3 consensus chỉ hợp lệ khi consensus khớp từng view `≥0.95`; 3-way tie dùng aggregate view; vẫn phải đủ speaker/support/gender evidence. |
| `SD-UI-LBAPI-01` | Cleanup timer chạy khi Local Bot API đang quản lý `tqueue.binlog`, `webhooks_db.binlog` hoặc per-bot `td.binlog` | Mọi `*.binlog*` bị loại khỏi cleanup trước `fuser`/`rm`; container không chết ở TQueue GC; callback không nhận khoảng trống `502` do cleanup. |
| `SD-INFO-01` | Mở `/subdub`, bảng giá, chọn giọng, Confirm, exact-price và receipt bằng admin rồi user thường | Hai account thấy cùng catalog `4` lane; Auto 2 ghi đúng `2`, Auto Multi ghi `3–8`; nữ/nam/Kho giọng/giọng riêng có nhãn riêng; MP4 là kết quả chính, SRT tải ở màn kết quả khi có phụ đề. Không còn copy “tối đa 16”. |
| `SD-PUBLIC-SOURCE-01` | User thường gửi video cần normalize rồi chọn Auto Multi | Workspace giữ hai file khác nhau: `original_source_for_acoustic.mp4` byte-identical với upload và `normalized_source.mp4` cho ASR/render; `_pipeline_source_path_override` trỏ file gốc, `_pipeline_saved_source_path` trỏ file normalized. Không thay Auto 2. |
| `SD-PUBLIC-JOB-01` | Đọc job `#76EAF3A29A` | `allowed_public`, nguồn đúng `9,869,032` bytes/SHA `83DE97B7...AD3E`; historical failure `fixed_vocal_gender_partition_unstable` trước ASR phải được regression public-source bắt lại. |
| `SD-PUBLIC-JOB-02` | Đọc job `#E937B761F8` | Phân loại là exact-price confirmation expired sau ASR/translation `60%`, không gán nhầm acoustic failure; `charged_xu=0`. |
| `SD-ADMIN-ROUTE-01` | Admin bấm nút `🔐 Admin` qua callback `menu|admin` | `localized_menu_content("admin", True, ...)` trả đúng Admin Control Center và các callback module quản trị; user thường vẫn không được mở admin. |
| `SD-CUSTOMER-RESUME-01` | Khách xác nhận exact quote sau Auto Multi preparation; cached SRT lệch signed sidecar đúng `1 ms` do serialize | Loader khôi phục toàn bộ timing/cue ID từ sidecar đã xác minh hash, không gọi lại ASR/translation và tiếp tục cùng prepared state. Lệch `>1 ms`, thiếu cue hoặc sai hash phải fail-closed. |
| `SD-CUSTOMER-RESUME-02` | Customer Auto Multi `5` speaker xác nhận exact quote; resume state đi qua JSON durable boundary | Chín mảng acoustic đã validation vẫn còn hoặc được khôi phục từ signed sidecar; `bounded_multi_acoustic_evidence` PASS, register `[high,low,low,high,low]`, không chạy lại acoustic/ASR/translation. Sidecar semantic sai hoặc scalar xung đột phải fail-closed; non-Multi không gọi helper. |
| `SD-ONE-CONFIRM-01` | User khách đã bấm Confirm cuối của SubDub; exact price được tính sau ASR/dịch | Không hiện/đòi Confirm lần hai: `subdub_final_confirmed` claim receipt đúng một lần, kiểm balance, rồi chạy thẳng TTS → mux → MP4/receipt. Admin và khách dùng cùng pipeline; khác biệt duy nhất là settlement. |

| `SD-AUTO-MULTI-TAIL-01` | Gửi video đã normalize có duration ffprobe `180.545s`; Deepgram word cuối kết thúc `180.629s` (`+0.084s`) | Auto Multi không được rơi về `AUTO_CAST_MANUAL_REQUIRED` ở `5%`. Parser phải clamp word cuối về `180.545s`; timeline overrun `>=0.100s`, NaN, đảo thứ tự hoặc duplicate vẫn phải fail-closed. Không gọi provider thêm trong unit test, không charge, không tạo job mới. |
| `SD-AUTO-MULTI-PROVIDER-DURATION-01` | Auto Multi nhận media/PCM `180.545s`, duration orchestration làm tròn `181s`, provider metadata có thể `181s` hoặc phân số, terminal word giao cắt EOF | Runner phải truyền timeline đã kẹp theo measured PCM khi declared–measured gap `<=0.5s`; word bắt đầu ngoài measured media, word không phải phần EOF-tail, span `>2.5s`, NaN, giảm thời gian hoặc duplicate phải bị từ chối an toàn. Không phụ thuộc provider metadata có được công nhận hay không. Nếu reject, receipt chỉ lưu reason/index/count aggregate, tuyệt đối không raw word/text/timestamp. Không tạo job mới trong unit test và không charge. |
| `SD-AUTO-MULTI-WORD-OVERLAP-01` | Deepgram trả word start tăng dần nhưng hai word kề nhau overlap `<=0.35s`, kể cả overlap qua ranh giới acoustic unit | Validator, unit builder và subsegment plan phải chấp nhận; giữ đủ index/word, dùng union end khi grouping/cue, compaction PCM và `original_speech_seconds` theo hợp interval để không cắt/đọc/đếm trùng. Overlap `>0.35s`, start đảo, NaN, end ngoài media hoặc duplicate phải fail-closed. Không liên quan aspect ratio và không gọi provider trong test. |

FAIL nếu test gọi provider, chạy hai local model song song, thay đổi exact-two,
hoặc hết timeout mà không fail-closed/cleanup.

| `UI-SM-06` | 🟡 vừa | Ghi chú: empty delete state | Pending delete dọn; danh sách và dữ liệu ghi chú không đổi |

## Admin Ticket navigation — 06/10/2026

| ID | Bước kiểm thử | PASS bắt buộc |
|---|---|---|
| `ADMIN-TICKET-BACK-01` | Trong fixture/staging có ít nhất `7` ticket ưu tiên cao, mở trang `2` (`offset=6`), mở một ticket, chọn `Soạn trả lời`; bấm Back tại prompt, rồi lặp lại và nhập nội dung để mở preview trước khi bấm Back | Cả hai Back quay về cùng danh sách ưu tiên cao trang `2` (`ticket|al|high|6`); pending reply được bỏ khi rời màn ticket; Back từ preview không gửi tin khách; không gọi provider, không thay đổi Xu hoặc dữ liệu production |
| `ADMIN-TICKET-NOTE-BACK-01` | Từ ticket ưu tiên cao trang `2` (`offset=6`), mở ticket → `Ghi chú admin`; kiểm tra Back tại prompt, rồi lặp lại và lưu ghi chú fixture | Back tại prompt bỏ pending và quay đúng ticket detail; sau khi lưu ghi chú, Back từ detail về đúng `ticket|al|high|6`; không gửi tin khách, không gọi provider, không thay đổi Xu hoặc dữ liệu production |
| `ADMIN-TICKET-ASK-BACK-01` | Từ ticket ưu tiên cao trang `2` (`offset=6`), mở ticket → `Hỏi thêm khách`; kiểm tra Back tại prompt và tại preview | Cả hai Back giữ đúng ticket detail và danh sách `high|6`, pending input bị xóa, không gửi tin khách; không gọi provider, không thay đổi Xu hoặc dữ liệu production |
| `ADMIN-TICKET-ASSIGN-ORIGIN-01` | Từ ticket ưu tiên cao trang `2` (`offset=6`), mở ticket detail rồi chọn `Nhận xử lý`; sau khi detail tải lại, chọn `Danh sách` | Danh sách quay đúng `ticket|al|high|6`; ticket được gán cho admin hiện tại trong fixture; không gửi tin khách, không gọi provider, không thay đổi Xu hoặc dữ liệu production |
| `ADMIN-TICKET-STATUS-ORIGIN-01` | Từ ticket ưu tiên cao trang `2` (`offset=6`), mở detail và lần lượt kiểm tra từng nút `Đã xử lý`, `Đánh dấu refund`, `Chờ provider` trên các fixture riêng; sau mỗi lần chọn `Danh sách` | Callback status giữ nguồn/trang `high|6`; detail sau cập nhật vẫn về đúng `ticket|al|high|6`; refund chỉ đổi trạng thái ticket, không cộng/trừ Xu; không gọi provider hoặc sửa dữ liệu production |
| `ADMIN-GUIDE-BACK-01` | Với từng module Admin có nút hướng dẫn, mở module → bấm một nút hướng dẫn → bấm nút Quay lại của handbook; thử một callback handbook cũ không có module context và xác nhận bằng tài khoản không phải admin | Mỗi handbook mới quay về đúng module nguồn; callback cũ không có context vẫn về Quản trị; tài khoản thường nhận từ chối, không render nội dung Admin; không thay đổi dữ liệu, Xu, job hoặc gửi tin khách |
| `ADMIN-RUNTIME-GUIDE-01` | Admin mở lần lượt Hệ thống, Bảo mật/DB và màn System cũ; kiểm tra shortcut Runtime rồi mở hướng dẫn | Cả 3 shortcut ghi `📘 Hướng dẫn Runtime` và mở cùng hướng dẫn; 2 module giữ origin trong callback, callback legacy giữ base action `menu|system_runtime_help`. Đây không phải lệnh tra runtime trực tiếp. Không tạo job, gọi provider hoặc thay đổi dữ liệu/Xu. Chỉ xác nhận live sau deploy |
| `ADMIN-BILLING-GUIDE-01` | Kiểm tra cả keyboard Billing module và legacy: mở lần lượt 4 hướng dẫn pending/duyệt/từ chối/PayOS; từ mỗi hướng dẫn bấm Back; thử callback bằng user thường | 8 shortcut ghi đúng hướng dẫn hoặc kế hoạch test, hiển thị lệnh tương ứng và Back về Billing. User thường nhận một alert từ chối, không render Admin và không dọn pending. Không duyệt/từ chối bill, sửa Xu, gọi provider hay truy cập dữ liệu production trong fixture |
| `ADMIN-RUNTIME-BACK-ORIGIN-01` | Admin mở Bảo mật/DB hoặc System Ops → Hướng dẫn Runtime → Quay lại; thử callback cũ không có context, context rỗng/sai và user thường | Hai Back mới quay đúng module nguồn; callback cũ giữ Hệ thống. Admin/Menu chính giữ nguyên; context sai nhận một alert hết phiên trước cleanup; user thường bị chặn trước cleanup. Không gọi provider, sửa dữ liệu/Xu hay tạo job |

## Admin Security/DB navigation — S12.19, 07/10/2026

| ID | Bước kiểm thử | PASS bắt buộc |
|---|---|---|
| `ADMIN-SECURITY-DB-BACK-01` | Fixture: Admin → Bảo mật/DB → DB Status → Nhật ký bảo mật → Làm mới → Quay lại. Lặp chiều Security Log → DB Status; kiểm tra nút backup bằng kết quả giả lập từ module và cả hai màn con. Thử user thường và origin sai. | Back trả đúng màn đã mở nút, refresh giữ origin. Backup giả lập không gọi DB thật; kết quả Back về màn phát nút. User thường/origin lạ có đúng một alert và không đọc dữ liệu, tạo backup hoặc cleanup pending. Các nút dưới 64 byte. Không gọi provider, ví hoặc production data. |

## Admin module child Back — S12.20, 07/10/2026

| ID | Bước kiểm thử | PASS bắt buộc |
|---|---|---|
| `ADMIN-MODULE-CHILD-BACK-01` | Fixture: từ Queue mở Queue Status/Help; Security/DB mở Sales Ready; Hệ thống mở Dashboard; Provider/Worker mở Provider Status, Smoke Test, Video job. Bấm refresh nếu có rồi Back. Lặp callback legacy và thử user thường/origin sai. | Cả 7 Back về module phát nút, refresh giữ nguồn. Legacy giữ Back cũ; các nút nghiệp vụ không đổi. Callback sai/user thường có một alert, không cleanup pending/đọc report/render. Dữ liệu báo cáo là fixture; không queue/provider/DB/ví/job/tin thật. |

## Admin Queue confirmation-guide Back — S12.21, 07/10/2026

| ID | Bước kiểm thử | PASS bắt buộc |
|---|---|---|
| `ADMIN-QUEUE-CONFIRM-BACK-01` | Fixture: từ Queue mở Unfreeze tools, Freeze video, Refund job; thử Back/Hủy tại prompt và xác nhận để đọc hướng dẫn lệnh rồi Back. Lặp callback legacy, user thường, context sai và guard bình thường/bảo trì. Không gửi lệnh thật. | Prompt Back/Hủy về Queue; acknowledgement Back về đúng prompt, rồi Back về Queue. Nội dung lệnh nguyên vẹn, legacy giữ menu trước. Origin sai/user thường bị chặn trước cleanup/render; callbacks ≤64 byte. Không thực hiện freeze/refund/ví/provider/DB/job/tin thật. |

## Admin Feedback Inbox — S12.22, 07/10/2026

| ID | Bước kiểm thử | PASS bắt buộc |
|---|---|---|
| `ADMIN-FEEDBACK-INBOX-NAV-01` | Fixture: Admin → CSKH → Góp ý admin với inbox trống, có một mục, lọc nhóm và 15 góp ý dài. Bấm Back và Home ở footer. Thử user thường; không chạy lệnh reviewed/resolved. | Back → CSKH/Home → menu chính qua handler đăng ký. SQL chỉ SELECT; filter đúng; 15 mục giữ đủ, mỗi tin ≤4.096 ký tự hiển thị, footer chỉ ở tin cuối. User thường bị chặn; không commit, provider, ví, job, production data hoặc tin thật. |

## Admin Ticket hub/read-only panels — S12.23, 07/10/2026

| ID | Bước kiểm thử | PASS bắt buộc |
|---|---|---|
| `ADMIN-TICKET-HUB-BACK-01` | Fixture: CSKH → Ticket admin → Back; hub → Thống kê/Mẫu trả lời → Back. Mở hai panel từ nhau, tự bấm lại, callback legacy; thử origin sai và user thường. Reports là fake, không cập nhật ticket. | Hub Back → CSKH; panel Back → hub hoặc đúng panel phát nút; self/repeat giữ origin; business callback list/search/status/reply/file nguyên vẹn. Legacy cleanup pending vẫn gọi; public/origin sai có một alert trước cleanup/report/render; nút ≤64 byte. Không DB/ví/provider/job/tin thật. |

## Media library stale callback — 06/10/2026

| ID | Bước kiểm thử | PASS bắt buộc |
|---|---|---|
| `MEDIA-LIBRARY-STALE-CALLBACK-01` | Trên fixture/staging có hai bộ kết quả A và B cho cùng user; mở keyboard A, tìm B rồi bấm Preview/Select/License trên A. Lặp với music, SFX và Pixabay. Thử nút A sau khi đổi showroom ↔ video add-on, bằng user khác, sau 10 phút, và callback cũ không có mã phiên. | Nút còn hạn chỉ đọc đúng mục của snapshot đã phát keyboard. Nút cũ, sai user/ngữ cảnh, hết hạn hoặc index không còn phải hiện cảnh báo hết hạn/không tìm thấy và không gọi helper preview/chọn. Nút License follow-up vẫn tham chiếu đúng track đã chọn. Không tạo job, gọi provider, trừ Xu, sửa dữ liệu production hoặc gửi tin khách. |

## Batch UI closure — 08/10/2026

| ID | Bước kiểm thử | PASS bắt buộc / bằng chứng |
|---|---|---|
| `UI-PROMPT-COPY-BACK-01` | Free Tools → Kho Prompt → danh mục → item → Copy → Back → danh mục. Không lưu/generate. | Hướng dẫn sao chép thủ công; Back khôi phục đúng text/ID gợi ý, không reroll. Fixture GREEN S12.35.75; live sau deploy |
| `UI-MARKETING-CSKH-FOLLOWUP-01` | CSKH → Marketing → loại → gợi ý → plan → từng follow-up → Back; lặp với custom brief và Admin legacy. Chỉ fixture, không đăng/gửi. | CSKH giữ suggestions→Marketing→CSKH; legacy giữ Admin. 5 tests GREEN S12.35.76 |
| `UI-MEMORY-SEARCH-SNAPSHOT-01` | Fixture search → View/Delete/Cancel/Back; thay token, hết TTL, ID ngoài kết quả và dùng user khác; thêm draft từ màn khác rồi Back hợp lệ. Không `delete_yes`. | Reject trước đọc note/cleanup đối với invalid; valid Back dọn draft đúng actor, giữ draft actor khác và exact result list. 6 regression GREEN S12.35.77 |
| `UI-OPERATOR-SYSTEM-CHILD-01` | Operator → System → mỗi guide/Providers → Details/Refresh nếu có → Back → System → Back; lặp legacy/public/invalid origin. | Cuối chuỗi về Operator; legacy về Admin; invalid/public dừng trước read/cleanup. 3 regression GREEN S12.35.78 |
| `UI-BUTTON-LATENCY-OWNER-DEFERRED-01` | Sau deploy, ghi vài vòng Account/Admin/product landing menu-only; gửi HH:MM:SS +07 và click-to-screen từng nút, kèm cách đo. | Ghép được với anonymous server phases; phân biệt wait/ACK/build/render/client. Chưa PASS; hoãn cho Owner S12.35.79 theo chỉ đạo |
| `UI-FREEHUB-MEMORY-ORIGIN-01` | Trên bot test/menu-only: `/start` → Free Tools → Notes/Docs → Create Note → Back → Memory root → Back; lặp khi vào Memory từ Main. Re-enter Free Tools rồi chạy `/menu`, `/start`, hoặc `/memory` trước khi mở Memory lại. Không lưu/xóa note hay mở công cụ tài liệu. | Free Tools-origin Back về Free Tools; Main-origin hoặc fresh-command Back về Main. `/menu` phải xóa origin vì alias `cmd_start`. Không thay đổi dữ liệu. Fixture RED/GREEN S12.35.103; tester chỉ xác nhận Telegram-client rendering sau delivery. |
| `STORAGE-ADDON-EXPIRED-CUSTOM-01` | Fixture: phát `storage|custom`, để pending hết TTL rồi gửi text thường; lặp với `/start`, nhập hợp lệ khi TTL còn hạn, và pending của user khác. Không xác nhận mua hàng. | Text thường sau expiry nhận thông báo đã hết hạn/chưa trừ Xu và menu Storage Add-on; handler tiêu thụ text để không rơi sang flow khác; chỉ xóa state của đúng user. Slash command tiếp tục tới command handler; input còn hạn vẫn đi tới xác nhận hiện hữu. Không gọi PayOS/provider, tạo đơn/job, trừ Xu, ghi DB production hoặc gửi Telegram thật. Regression S12.35.147: 6 tests GREEN. |

## Product Video reference lifecycle S04 - 03/11/2026

| ID | Bước kiểm thử | PASS bắt buộc / giới hạn |
|---|---|---|
| `PV-REFERENCE-S04-01` | Chạy full wire + reference transport/security + native Self-shot I2V với guard. | 46/46; task đang chạy được2 GET, terminal đúng1 GET; không POST, reference giữ/xóa đúng trạng thái. Gửi mới thiếu quyền bị chặn trước HTTP; TTL giữ trước hạn/xóa sau hạn. Không coi đây là provider/Telegram live proof. |

## Product Video catalog/Tail contract - 02/11/2026

| ID | Bước kiểm thử | PASS bắt buộc / bằng chứng |
|---|---|---|
| `PV-CATALOG-TAIL-CURRENT-01` | Chạy đầy đủ 3 file test trong `docs/reports/PRODUCT_VIDEO_CATALOG_TAIL_TEST_RECONCILIATION_20261102.md`, không gọi provider hoặc production. | 148 case PASS; Storyboard nhận 400/800 và chặn 8 tier khác; Long Series confirm chống lặp; `video_long` vẫn không confirm được. Không dùng kết quả contract này để đóng live gate #1155/#1460. |

## Product Video S01 - 03/11/2026

| ID | Bước kiểm thử | PASS bắt buộc / giới hạn |
|---|---|---|
| `PV-CATALOG-S01-01` | Chạy đủ ba suite catalog trong report `PRODUCT_VIDEO_REMAINING_CONTRACTS_20261103.md` với guard, không deselect callback. | 122/122; Storyboard/Self-shot đúng tier và modality, Local/Film enabled, video_long blocked, giá theo config hiện hữu. Không provider/job/production write. |
| `PV-CALLBACK-S01-02` | Fixture chọn Reference500 bằng callback phát từ keyboard; thử Reference400 và Trend9999. | Hợp lệ lưu package/invoice và render invoice một lần; không hợp lệ có đúng ValueError quality_tier_not_supported, không lưu tier sai, render quality. Lỗi bất kỳ hoặc DB access không được tính PASS. |
| `PV-ENGINE-S02-01` | Offline: chạy engine matrix cùng native Self-shot I2V và Storyboard dual-tier với guard. | 82/82; kiểm tra route/capability/executor riêng, Storyboard2x8s, model sai bị chặn; resolver delta theo từng product và payload thật từ encoder. Không gọi provider hay tính là MP4 live. |
| `PV-TAIL-S03-01` | Offline: Tail15 hiện hành + Tail18 + manual-entry với guard. | 37/37; Add-on/Review đúng thứ tự, Back đúng owner/version, tier/giá hiện hữu, prompt giữ nguyên, unknown9999 bị chặn; status cần artifact + delivery mới hoàn tất. Không tác động bot/worker thật. |
| `PV-IDENTITY-B14-01` | Offline: gọi invoice/project B14 bằng Trend/AI Prompt rõ ràng kèm generic plan và flow-kind cũ; đối chiếu Storyboard rõ ràng và legacy không product. | Giữ product và generic tier8002143 Xu; Storyboard thật/cũ1714 Xu, tổng3086/2 cảnh. Không tạo job/outbox. RED4/3 -> regression393 đạt; chỉ2 predicate được Owner duyệt, chưa deploy/live. |

## Product Video Storyboard Tail duration - 10/11/2026

| ID | Bước kiểm thử | PASS bắt buộc / giới hạn |
|---|---|---|
| `PV-STORYBOARD-TAIL-DURATION-01` | Offline: chạy quality integrity cùng current menu/pricing và Tail18 với guard; chọn Storyboard400/800, đối chiếu AI Real/Trend/Script800 và thử đủ8 tier Storyboard không hỗ trợ. | Storyboard400/800 giữ8s/cảnh trong snapshot/hash/handoff; generic800 giữ10s;8 tier sai bị chặn trước mutation. RED33 đạt/1 lỗi -> GREEN34/34; outbound0, không import Bot, không provider/job/DB production/ví. Full compile/CI là gate riêng; chưa deploy/live, không tính là MP4 hoặc Telegram delivery. Xem PRODUCT_VIDEO_STORYBOARD_TAIL_DURATION_20261110.md. |
