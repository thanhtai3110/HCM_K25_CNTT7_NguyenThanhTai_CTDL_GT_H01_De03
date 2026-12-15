# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 03
- **Họ tên:** Nguyễn Thành Tài
- **Lớp:**KS25-HCM-CNTT7
- **Link repository:**https://github.com/thanhtai3110/HCM_K25_CNTT7_NguyenThanhTai_CTDL_GT_H01_De03.git
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** ChatGPT
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**https://chatgpt.com/share/6b20ac32-d658-83ec-8e7f-a81055e6cdae

## 4.6. Thú cưng rời hàng chờ

> Chấm trực tiếp trên file petjoy/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file petjoy/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                       [100%]
2 passed in 0.01s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("PJ-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có PJ-111, thú cưng đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng PJ-111, PJ-222, PJ-333; thú cưng cuối rời hàng, sau đó thêm PJ-444
   roi_hang trả True; to_list() = ['PJ-111', 'PJ-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm PJ-444: to_list() = ['PJ-111', 'PJ-222', 'PJ-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng PJ-111, PJ-222; gọi roi_hang("PJ-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['PJ-111', 'PJ-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | Không có lỗi |
| TH2. Hàng chỉ có 1 thú cưng, thú cưng đó rời hàng | Đúng | Không có lỗi |
| TH3. Thú cưng cuối rời hàng, sau đó thêm 1 thú cưng mới | Đúng | Không có lỗi |
| TH4. Mã thú cưng không có trong hàng | Đúng | Không có lỗi |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | O(n) | Phải duyệt hết n node nếu giá trị cần tìm nằm ở cuối hàng hoặc không có trong hàng. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1) | Chỉ cần thay đổi liên kết, cập nhật head, tail nếu cần và giảm _size đi 1. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm, độ phức tạp vẫn là O(n). Vì khi đổi sang danh sách liên kết đôi vẫn phải duyệt từng node để tìm giá trị cần xóa, còn việc gỡ node khi đã biết vị trí chỉ mất O(1).