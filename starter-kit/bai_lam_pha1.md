# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 04
- **Họ tên:** Huỳnh Quốc Huy
- **Lớp:** 
- **Link repository:** https://github.com/quoczhuy/CNTT7_CTDL-GT_H04
- **Hệ điều hành:** macOS
- **Phiên bản Python:** 3.14.6

## 4.1. Phân tích độ phức tạp

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|---|---|---|
| tim_o_to | $O(n)$ | Trong trường hợp xấu nhất (không tìm thấy hoặc nằm cuối danh sách), vòng lặp `for` phải duyệt qua toàn bộ $n$ phần tử của `ds_o_to`. |
| loc_trung | $O(n^2)$ | Vòng lặp `for` chạy $n$ lần và ở mỗi lần lặp, phép kiểm tra `not in ket_qua` phải duyệt tuyến tính qua danh sách `ket_qua` có kích thước tối đa lên đến $n$ phần tử. |
| goi_het | $O(n^2)$ | Vòng lặp `while` chạy $n$ lần và mỗi lần gọi `ds_cho.pop(0)` tốn $O(n)$ thời gian để dịch chuyển toàn bộ các phần tử còn lại sang trái. |

## 4.2. Hàng ô tô chờ sửa

> Chấm trực tiếp trên file autofix/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch sửa chữa có nút Hoàn tác

> Chấm trực tiếp trên file autofix/lich_sua.py.

- [x] huy_sua
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file autofix/lich_sua.py.

- [x] hoan_tac đẩy thao tác vào _lam_lai
- [x] lam_lai
- [x] dat_sua, huy_sua xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file autofix/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
