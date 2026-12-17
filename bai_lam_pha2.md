# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên:**
- **Lớp:**
- **Link repository:** https://github.com/NomNom-star/HNKS25-CNTT2_CTDL_GT_H10
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** GPT
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://chatgpt.com/c/6b239181-b77c-83ec-a702-6f5c6ed52b9d

## 4.6. Máy rời hàng chờ

> Chấm trực tiếp trên file phonedoc/hang_doi.py (phương thức roi_hang).

- [ ] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file phonedoc/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                                                                                                      [100%]  ![alt text](image.png)
2 passed in 0.02s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("BH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có BH-111, máy đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng BH-111, BH-222, BH-333; máy cuối rời hàng, sau đó thêm BH-444
   roi_hang trả True; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm BH-444: to_list() = ['BH-111', 'BH-222', 'BH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng BH-111, BH-222; gọi roi_hang("BH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | | |
| TH2. Hàng chỉ có 1 máy, máy đó rời hàng | | |
| TH3. Máy cuối rời hàng, sau đó thêm 1 máy mới | | |
| TH4. Mã bảo hành không có trong hàng | | |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value |O(n) | |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) |O(1) | |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không. Khi chuyển sang danh sách liên kết đôi, độ phức tạp tổng thể của roi_hang() vẫn là O(n). Vì việc tìm node có giá trị cần xóa vẫn phải duyệt danh sách, mất O(n). Danh sách liên kết đôi chỉ giúp gỡ node nhanh hơn với O(1) nhờ có liên kết đến node trước và node sau.