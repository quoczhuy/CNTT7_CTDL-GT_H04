# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 04
- **Họ tên:** Huỳnh Quốc Huy
- **Lớp:** HCM_K25_CNT7
- **Link repository:** https://github.com/quoczhuy/CNTT7_CTDL-GT_H04
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**
  (Dán link Share cuộc trò chuyện vào đây – xoá dòng này)

## 4.6. Ô tô rời hàng chờ

> Chấm trực tiếp trên file autofix/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file autofix/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
..                                                                       [100%]
2 passed in 0.01s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("PS-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có PS-111, ô tô đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng PS-111, PS-222, PS-333; ô tô cuối rời hàng, sau đó thêm PS-444
   roi_hang trả True; to_list() = ['PS-111', 'PS-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm PS-444: to_list() = ['PS-111', 'PS-222', 'PS-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng PS-111, PS-222; gọi roi_hang("PS-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['PS-111', 'PS-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng | |
| TH2. Hàng chỉ có 1 ô tô, ô tô đó rời hàng | Đúng | |
| TH3. Ô tô cuối rời hàng, sau đó thêm 1 ô tô mới | Đúng | |
| TH4. Mã phiếu sửa không có trong hàng | Đúng | |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value | $O(n)$ | Trong trường hợp xấu nhất (node cần tìm nằm ở cuối hàng hoặc không tồn tại), vòng lặp `while` phải duyệt tuần tự qua toàn bộ $n$ node từ `head` đến `tail`. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | $O(1)$ | Khi đã có con trỏ tới node cần gỡ và node đứng trước nó, ta chỉ cần cập nhật trực tiếp một số cố định các liên kết con trỏ (`next`, `head`, `tail`) và giảm `_size` mà không cần duyệt lại hàng đợi. |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Độ phức tạp thời gian của cả hàm `roi_hang` vẫn là $O(n)$ (không giảm) vì hàm nhận tham số đầu vào là giá trị `value` nên vẫn phải duyệt tuần tự qua tối đa $n$ node để tìm ra node đầu tiên chứa giá trị đó.