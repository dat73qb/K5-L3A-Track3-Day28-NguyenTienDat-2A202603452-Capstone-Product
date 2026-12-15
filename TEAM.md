# Thành viên và phân công · Day 28 Track 3

- Tên nhóm: Cá nhân — Nguyễn Tiến Đạt (MSHV đầy đủ: `2A202603452`, làm cá nhân theo cho phép của giảng viên)
- Mã nhóm (ghi giống hệt trong `TEAM.txt`): `DAT_2A202603452`

> Ghi chú: Làm bài cá nhân và kiêm đủ 5 vai `P1–P5`. Cột MSHV ghi phần chữ số `202603452` (từ `2A202603452`, chữ số cuối `2` → lát cắt `new_policy`) theo đúng quy ước của `run.py submit-check`, trỏ về cùng một tệp phân tích cá nhân `submission/INDIVIDUAL/202603452.md`.

| Họ và tên | MSHV | Vai | Phần việc |
| --- | --- | --- | --- |
| Nguyễn Tiến Đạt | 202603452 | P1 | Trưởng hợp đồng: viết `starter/contracts.py`, kiểm 5 ranh giới × 3 loại ca (CP1) |
| Nguyễn Tiến Đạt | 202603452 | P2 | Trưởng đo: viết `starter/full_chain.py`, `starter/compare.py`, thống kê pass^k, CI, McNemar (CP2, CP4) |
| Nguyễn Tiến Đạt | 202603452 | P3 | Trưởng quy lỗi: viết `starter/attribution.py`, lập bảng nhãn lỗi và thứ tự sửa (CP3) |
| Nguyễn Tiến Đạt | 202603452 | P4 | Trưởng sửa sản phẩm: sửa B1–B5, ca biên T1–T5 và ST2 trong `product/*.py` (CP4) |
| Nguyễn Tiến Đạt | 202603452 | P5 | Trưởng hồ sơ và demo: viết `starter/readiness.py`, `READINESS.md`, `REPORT.md`, `DEMO_SCRIPT.md`, tag nộp (CP0, CP5, CP6) |

| Mã | Vai | Dẫn chặng | Việc chính |
| --- | --- | --- | --- |
| P1 | Trưởng hợp đồng | CP1 (15–55′) | `starter/contracts.py`; mỗi ranh giới có ca đúng, thiếu, độc |
| P2 | Trưởng đo | CP2, CP4 so cặp | `starter/full_chain.py`, `starter/compare.py`; mọi số có k, n, CI |
| P3 | Trưởng quy lỗi | CP3 (90–125′) | `starter/attribution.py`; bảng nhãn trước/sau, lý do chọn chỗ sửa |
| P4 | Trưởng sửa sản phẩm | CP4 (125–170′) | `product/*.py`; mỗi lỗi một commit, chạy lại `all` sau mỗi lỗi |
| P5 | Trưởng hồ sơ và demo, điều phối | CP0, CP5, CP6 | `starter/readiness.py`, `READINESS.md`, `DEMO_SCRIPT.md`; giữ giờ và tag |

Nhóm 4 người: P2 kiêm P5. Nhóm 3 người: P1 kiêm P3, P2 kiêm P5. Ở CP4, cả nhóm cùng đọc bảng quy lỗi; P4 sửa, một người khác đọc lại diff trước khi commit.

Điền tệp này trước phút 15. Cột MSHV chỉ ghi chữ số: `submit-check` dùng nó để tìm `submission/INDIVIDUAL/<MSHV>.md` của từng người, và chữ số cuối chọn lát cắt phân tích cá nhân.
