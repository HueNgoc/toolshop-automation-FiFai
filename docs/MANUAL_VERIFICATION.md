# Manual Verification - Toolshop Sprint 3

## Phạm vi

- BUGGY: `https://with-bugs.practicesoftwaretesting.com`
- PROD tham chiếu: `https://practicesoftwaretesting.com`
- Báo cáo CI liên quan: [BUG_REPORT.md](BUG_REPORT.md), run [#46913537266](https://github.com/HueNgoc/toolshop-automation-FiFai/actions/runs/46913537266), commit `d065278`.

## Kết quả xác minh

Theo kết quả kiểm thử thủ công do nhóm cung cấp, thành viên trong nhóm đã thực hiện các bước tái hiện và tái hiện thành công cả sáu bug trên BUGGY.

| Bug ID | Bug Description | Manual Verification Result | Status |
|---|---|---|---|
| BUG-001 | API tìm kiếm `wrench` trả về tên sản phẩm không khớp từ khóa. | Reproduced successfully | PASS |
| BUG-002 | API `POST /carts` trả 404; lỗi tự động phát sinh trong fixture `new_cart` trước thân test. | Reproduced successfully | PASS |
| BUG-003 | Giá dòng hàng trong giỏ bằng `$00.00` khi đơn giá `$12.58` và số lượng là 2. | Reproduced successfully | PASS |
| BUG-004 | Thiếu nút Continue Shopping trên trang giỏ hàng. | Reproduced successfully | PASS |
| BUG-005 | Form đăng nhập rỗng không hiện lỗi bắt buộc cho email và mật khẩu. | Reproduced successfully | PASS |
| BUG-006 | Catalog không hiện thông báo khi response danh sách sản phẩm rỗng. | Reproduced successfully | PASS |

Không có tên người xác minh hoặc ngày kiểm thử cụ thể được cung cấp. Kết quả PROD cho từng bug cũng chưa được cung cấp dưới dạng manual verification; trạng thái trong bảng chỉ xác nhận tái hiện trên BUGGY.

## Phân biệt bằng chứng

Các ảnh trong `docs/screenshots/` và trace trong artifact `report-buggy` là bằng chứng CI, không phải ảnh/video riêng của lần kiểm thử thủ công. BUG-001 và BUG-002 là test API nên artifact có trace tương ứng nhưng không có screenshot. Chi tiết tên trace và screenshot CI được liệt kê trong [BUG_REPORT.md](BUG_REPORT.md).

Không có screenshot hoặc video manual testing riêng được cung cấp.
