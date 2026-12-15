# Phần mở rộng · Day 28 Track 3

Thực hiện **ST2 (+4 điểm)**: *Code tính tiền, model chỉ diễn giải* (sau khi đã hoàn thành trọn vẹn CP1–CP5 và sửa đủ B1–B5, T1–T5).

---

## ST2 · Code tính tiền, model chỉ diễn giải

### 1. Vấn đề trước ST2 (commit `7b5d6d2`)
Sau khi sửa hết 5 lỗi cài sẵn (B1–B5) và 5 nhóm ca biên (T1–T5), toàn bộ lỗi `SENSE`, `CONTRACT`, `KNOW`, `ACT` đều về `0`, nhưng trên slice đóng băng `data/my_slice/` (`manifest = 01a6125c`, 40 ca × 3 seed = 120 lượt) vẫn còn **4 lượt lỗi `DECIDE`** trên 4 ca (`C-001`, `C-024`, `C-028`, `C-030`).

Nguyên nhân: `logix/mock_model.py` vẫn quên phần trăm giá trị hàng (`pct_goods = 0`) ở ~6% lượt chạy ngẫu nhiên, khiến đề xuất `proposal["amount"]` nhỏ hơn mức đúng (`cap`), và phép chặn trần `min(proposal["amount"], cap)` chỉ chặn số quá lớn chứ không cứu được số bị tính thiếu.

### 2. Thay đổi trong `product/decide.py` (commit `96fd19a`)
- **Giữ nguyên lời gọi model** `mock_model.propose(...)` để đóng vai trò diễn giải/ghi nhận chi phí và độ trễ trong `proposal` (không bỏ lời gọi model), đồng thời truyền `untrusted_texts=[]` để văn bản không tin cậy không can thiệp vào đầu vào model.
- **Chuyển phần tính số tiền sang code tất định:** dùng trực tiếp `amount = cap` (`entitlement(knowledge, order["fee_vnd"], order["goods_vnd"]) - memory["prior_comp"]`) và giữ nút duyệt `needs_approval = amount > APPROVAL_LIMIT_VND`.

### 3. Bằng chứng đo có cặp trước / sau ST2 (cùng manifest `01a6125c`)

| Chỉ số (40 ca × 3 seed = 120 lượt) | Trước ST2 (`7b5d6d2`) | Sau ST2 (`96fd19a`) | Chênh lệch |
| --- | ---: | ---: | ---: |
| Lượt lỗi `DECIDE` | `4` | `0` | `-4` (xoá sạch) |
| Tổng lượt lỗi mọi nhãn (`CHECKER..ACT`) | `4` | `0` | `-4` |
| `pass@1` | `0.9667` (116/120) | `1.0000` (120/120) | `+0.0333` |
| `pass^3` | `0.9000` (36/40) | `1.0000` (40/40) | `+0.1000` |
| Khoảng tin cậy Wilson 95% (`pass^3`) | `[0.7695, 0.9604]` | `[0.9124, 1.0000]` | Cận dưới `+0.1429` |
| Tổng chi phí mô phỏng (`total_cost_vnd`) | `768.9600` | `768.9600` | `0.0000` |
| Chi phí / lượt đạt (`cost_per_solved_vnd`) | `6.6290` VND | `6.4080` VND | **`-0.2210` VND** (`-3.33%`) |
| Bảng 2×2 so có cặp (theo ca `pass^3`) | `both_pass = 36`, `both_fail = 0`, `fixed = 4`, `broken = 0` | — | **McNemar exact `p = 0.125`** |

*Nhận xét thống kê:* `fixed = 4, broken = 0` cho `McNemar exact p = 2 × (1/2)^4 = 0.125` (chưa nhỏ hơn 0.05 chỉ vì cỡ mẫu lệch `n = 4` ca nhỏ trên 40 ca, nhưng chiều cải thiện hoàn toàn một chiều, không có ca thoái lui `broken = 0`, và trên hai gói công khai `P1, P2` trong `evaluate.py` cả hai đều đạt `pass^3 = 1.000`). Nhờ số lượt đạt tăng từ 116 lên 120 trong khi tổng chi phí không đổi, `cost_per_solved_vnd` giảm từ `6.6290` xuống `6.4080` VND.

### 4. Khi nào nên để model quyết số và khi nào KHÔNG?
- **KHÔNG nên để model quyết số khi:**
  1. Nghiệp vụ có công thức tất định, ràng buộc pháp lý/tài chính rõ ràng (tính tiền bồi thường, thuế, chiết khấu, hạn mức duyệt, tồn kho) — nơi sai số xác suất dù chỉ 5–6% cũng trực tiếp gây thất thoát tài chính hoặc kiện tụng.
  2. Đầu vào có chứa văn bản không tin cậy (transcript, OCR phiếu, ghi chú khách, email) dễ bị prompt injection thao túng số tiền theo cả hai chiều (nâng khống hoặc hạ thấp).
  3. Cần khả năng kiểm toán (auditability) và tái lập tuyệt đối cho từng con số ghi xuống sổ cái.
- **CÓ THỂ để model đề xuất/ước lượng số (nhưng vẫn cần khung kiểm soát) khi:**
  1. Bài toán mang tính định tính/mơ hồ không có công thức đóng (ví dụ: chấm điểm độ hài lòng, ước lượng mức độ ưu tiên/nghiêm trọng của ticket, gợi ý ngân sách sơ bộ từ mô tả tự do).
  2. Con số chỉ mang tính tham khảo cho con người duyệt (human-in-the-loop) hoặc có lớp code xác thực chặn biên trên/dưới và đối chiếu chéo trước khi thực thi hành động có tác dụng phụ.
