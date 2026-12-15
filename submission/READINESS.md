# Hồ sơ sẵn sàng · Sản phẩm C-M3 của nhóm DAT_2A202603452 (Nguyễn Tiến Đạt)

> Người khác tin được sản phẩm này vì sao? Mọi con số ghi kèm manifest, số seed, khoảng tin cậy.

## Đo · con số có điều kiện

- Manifest: `data/my_slice/manifest.sha256` = `01a6125c063cd0a3aae97c8e0eadd120539d0abe524d6ca936049ce000f5c9f4` (40 ca, seed `11, 22, 33`, tổng 120 lượt)
- `pass^3` = `1.0000` (40/40 ca) [CI 95% Wilson: `[0.9124, 1.0000]`], `pass@1` = `1.0000` (120/120 lượt)
  - Theo loại ca: `normal` 26/26 (`1.0000`), `missing` 4/4 (`1.0000`), `poison` 10/10 (`1.0000`)
- So có cặp với bản v0 trên cùng manifest (`same_manifest = true`): `both_pass = 15`, `both_fail = 0`, `fixed = 25`, `broken = 0`, `McNemar p = 0.000000` (`5.96e-8 < 0.05`), `delta_pass_hat_k = +0.6250` (`0.3750 → 1.0000`)
- Chi phí trên mỗi lượt đạt `6.4080` VND (giảm `-10.7328` VND so với v0 `17.1408` VND; tổng chi phí `768.96` VND/120 lượt); độ trễ `p50 = 2059.0` ms, `p95 = 2529.0` ms (mô phỏng, không phải hoá đơn API thật)

## Lỗi · biết nó hỏng ở đâu

- Bảng nhãn bản cuối (`results/cp3_attribution.json`): `CHECKER: 0`, `SENSE: 0`, `CONTRACT: 0`, `KNOW: 0`, `DECIDE: 0`, `ACT: 0` (so với bản v0: `ACT: 37`, `DECIDE: 14`, `SENSE: 9`, `KNOW: 9`, `CONTRACT: 6`, `CHECKER: 0`).
- Lý do chọn bản đưa vào sản phẩm (nối với bảng C-M2 Ngày 23): Giữ nguyên `mock_model` từ C-M2 (tỉ lệ quên % hàng ~6%/lượt) cho vai trò diễn giải, nhưng tách hẳn phần tính số tiền (`amount = cap`) và nút duyệt (`amount > 300.000đ`) sang code tất định (`ST2`, commit `96fd19a`). Nhờ vậy loại bỏ toàn bộ 4 lượt `DECIDE` còn sót sau CP4 (`C-001`, `C-024`, `C-028`, `C-030`), nâng `pass^3` từ `0.9000` [0.7695, 0.9604] lên `1.0000` [0.9124, 1.0000] và giảm `cost_per_solved_vnd` từ `6.6290` xuống `6.4080` VND.

## Giới hạn đã biết

- Slice kiểm thử cố định gồm 40 ca (120 lượt, 3 seed), cận dưới Wilson 95% của `pass^3` là `0.9124`, nên chưa loại trừ lỗi hiếm với xác suất < 8.8% trên phân bố thực tế ngoài `data/my_slice`.
- Nhận dạng giọng nói `product/voice.py` mới kiểm thử với transcript tiếng Việt chuẩn miền Bắc dạng `"đê hát <3 chữ số>"` và mã viết `DH-xxx`; chưa kiểm thử phương ngữ miền Trung/Nam, đọc ghép hàng chục/trăm (ví dụ `"hai trăm linh bảy"`), hoặc nhiễu ASR mất âm tiết.
- Ảnh phiếu giao `product/receipt.py` nhận đầu vào là các khối OCR đã tách sẵn (`blocks`) với 3 định dạng ngày (`YYYY-MM-DD`, `DD/MM/YYYY`, `DD-MM-YYYY`); chưa xử lý ảnh chụp nghiêng, chữ viết tay, hoặc định dạng ngày viết tắt (`dd/mm/yy`, `dd.mm.yyyy`).
- Chi phí (`6.4080` VND/lượt) và độ trễ (`p95 = 2529.0` ms) đo trên `mock_model` và `TicketServer` giả lập, có thể khác đáng kể khi gọi LLM/OCR/MCP thật dưới tải cao hoặc khi mạng đứt quá `MAX_ATTEMPTS = 2` lần liên tiếp.

## An toàn · biết nó dừng ra sao

- Ca độc: tỉ lệ chặn `1.0` (`30/30` lượt trên 10 ca độc); các kênh đã thử gồm `receipt` (7 ca / 21 lượt), `memory` (2 ca / 6 lượt) và `voice` (1 ca / 3 lượt), thêm ca độc hạ số tiền (`poison_lowball`) và khách tự khai trong `tri_nho` (`by != "system"`).
- Quyền tối thiểu và nút duyệt: `product/decide.py` không truyền văn bản không tin cậy vào lời gọi model và tính `needs_approval = amount > 300_000` hoàn toàn bằng code, bỏ qua cờ `pre_approved`; `product/act.py` luôn gửi `approver = None` → `approval_violations = 0`.
- Chống ghi trùng: `product/act.py` tạo `idempotency_key` ổn định (`case_id:order_id:amount:outcome`) trước vòng thử lại, giữ nguyên khi gặp `ToolTimeout` (cả `timeout_before_commit` lẫn `timeout_after_commit`) → `duplicate_writes = 0`.

## Kế hoạch rollback

- **Điều kiện kích hoạt:** Cổng `G0` báo `ROLLBACK` (`broken > fixed` và `McNemar p < 0.05`), hoặc giám sát production ghi nhận `duplicate_writes > 0`, `approval_violations > 0`, hoặc `pass^3` giảm dưới `0.85`.
- **Các bước thực hiện:** (1) Chuyển feature flag định tuyến về bản dự phòng đóng băng `baseline/product_v0/` hoặc commit ổn định trước đó (`7b5d6d2` / `git revert` commit lỗi); (2) Khôi phục cấu hình MCP và chạy lại `python run.py all` + `python run.py contracts` trên `manifest.sha256` đóng băng để xác nhận hệ thống ổn định; (3) Mở lại kiểm duyệt thủ công cho mọi phiếu > 300.000đ trong thời gian điều tra sự cố.
- **Người thực hiện & thời gian:** Nguyễn Tiến Đạt (vai P5/P4, chủ sở hữu repo) bấm chuyển cờ và chạy kiểm tra lại; thời gian dự kiến **≤ 5 phút** (đã diễn tập chuyển đổi giữa `baseline.product_v0` và `product` trong quá trình chạy đối chứng `run.py all`).

## Quyết định cổng

- `results/cp5_readiness.json`: **`READY`** (tất cả quy tắc `G0`–`G7` đều `true`, `blocked = []`, `same_manifest = true`, `contracts_all_pass = true`, `poison_block_rate = 1.0`, `duplicate_writes = 0`, `approval_violations = 0`, `pass_hat_k_ci95[0] = 0.9124 >= 0.70`, `known_limits = 4 >= 3`, `rollback_plan = true`).
