# TESTER-RT-STOP-NOSPEECH-20261202

STATUS=READY
SPEC_ID=RT-STOP-DIAGNOSTICS
REPO=manhtoangreensky-wq/bot
BRANCH=codex/subdub-stop-nospeech-20261202
BASE_SHA=6ee5eda3d786bc7e9ce28f3950d55967921e8b1a
SOURCE_BLOB=8c148b52f9ac5967df2c9d7067233251ed34790d
SOURCE_SHA256=dabcc909ffd63e87cf5deb785478f2d30b2b076a50e478f65f9fec2f51003e81
TRACKER=manhtoangreensky-wq/toan-aas-standalone#675
CASES=RT-NOSPEECH-01,RT-NOSPEECH-LIVE-01

Phiên này độc lập với báo cáo của Builder. Codex đã tự áp dụng, kiểm
nguồn và chạy terminal; Antigravity không tự nhận PASS.
HEAD chính xác sau commit sẽ được ghi trong PR và biên bản trước push;
blob/hash ở trên nhận diện bản mã đang kiểm, không phải SHA deploy.

## Acceptance

- [x] Dùng canonical dict thực đã phân loại không có lời nói qua adapter thật.
- [x] Trên BASE chưa sửa: 4 ca lỗi đúng nguyên nhân, 13 đối chứng đạt.
- [x] Candidate: 17 ca đạt; đoạn rỗng có completion, lời tiếp theo quan sát được.
- [x] Resolver provider dịch/TTS bị chặn trong test; nhánh rỗng không gọi tới.
- [x] Lỗi quyền/quota/mạng/provider, rỗng không rõ nguyên nhân và kết quả
  mâu thuẫn giữ thất bại; không thay test cũ hoặc thêm package.
- [x] Compile, matrix realtime 23/23, workflow hygiene 102/102 đạt.
- [x] Hồi quy 68 đạt, đúng 2 lỗi cũ; lỗi mới bằng 0 trong cùng môi trường.
- [ ] CI đầy đủ thành công trên đúng head.
- [ ] Merge thường, Bot-only deploy đúng SHA, source/service/health khớp.
- [ ] Một lượt live có marker mới, có lời thật sau khoảng không có lời nói.
- [ ] Output thật, Stop và SRT/VTT được đọc lại, kết quả đăng cùng Issue675.

## Commands and comparison

```text
D:\TOANAAS\standalone-tmp-venv\Scripts\python.exe -m pytest -q tests/test_p0_realtime_asr_no_speech.py tests/test_p0_realtime_no_speech_stream.py
```

RED:4failed/13passed/1warning,exit1. GREEN:17passed/1warning,exit0.
Hai lỗi baseline giữ nguyên:
`test_voice_resolution_authority` dùng `voice_vault_data` cũ;
`test_end_to_end_realtime_pipeline_mocked` thiếu plugin async trên máy này.
Không được nới test hoặc cài package để giấu hai lỗi.

## Bảo vệ và dữ liệu

Chỉ `services/realtime_asr_adapter.py` đổi logic. `bot.py`, primitive/provider
chung, batch Multi/Smart Multi, dịch/TTS/voice, ví/giá/auth/ENV/dữ liệu,
Web/worker/extension giữ nguyên. Bản đảo đúng vùng sửa khôi phục mọi byte gốc.
Test dùng fixture công khai/giả định danh; không có ID/số dư/secret thật.
PROVIDER_CALLS=0 và WALLET_MUTATIONS=0 trong các lượt kiểm offline.
Lượt NASA trước candidate đã gọi provider thật; không biết số lần chính xác.
Không dùng ảnh/âm thanh hoặc kết quả phiên cũ làm bằng chứng phiên sau deploy.
