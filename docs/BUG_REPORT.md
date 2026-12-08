# BUG_REPORT - Toolshop BUGGY

## 1. Thông tin chung

**Dự án:** Toolshop Automation - FiFai

**Phạm vi:** Kiểm thử UI, API và BDD trên hai phiên bản PROD và BUGGY.

### CI run ban đầu

- Run: [GitHub Actions run #46913537266](https://github.com/HueNgoc/toolshop-automation-FiFai/actions/runs/46913537266)
- Ngày chạy: 2026-12-02
- Commit: `d065278`
- Branch: `feature/LyHue-sprint3`
- Artifact: `report-buggy`

### CI run mới nhất

- Run: [GitHub Actions run #48093881872](https://github.com/HueNgoc/toolshop-automation-FiFai/actions/runs/48093881872)
- Ngày chạy: 2026-12-08
- Commit: `2ef1aa5`
- Branch: `feature/HueLy-hoan-thien`
- Artifacts: `report-buggy`, `report-chromium`, `report-firefox`, `report-webkit`

### Môi trường kiểm thử

- PROD: `https://practicesoftwaretesting.com`
- BUGGY: `https://with-bugs.practicesoftwaretesting.com`
- BUGGY branch: `sprint5-with-bugs`
- CI: Ubuntu, Python 3.12, Playwright.
- BUGGY sử dụng hash routing với `ROUTE_PREFIX=/#`.
- Các test API sử dụng `APIRequestContext`, không thực hiện thao tác trực tiếp trên trình duyệt.

### Tiêu chí ghi nhận bug

Chỉ ghi nhận bug chính thức khi:

- Test PASS trên PROD và FAIL trên BUGGY.
- Có bằng chứng kiểm thử.
- Có đối chiếu Expected và Actual.
- Nhiều test cùng phát hiện một nguyên nhân gốc chỉ được tính là một bug.

Kết quả CI run #19:

- Chromium: PASS.
- Firefox: PASS.
- WebKit: PASS.
- BUGGY regression: có test thất bại, đúng mục đích của job kiểm thử phiên bản BUGGY.

Kết quả job BUGGY trong run #19: 17 test thất bại, 27 test thành công và 1 lỗi ở bước setup/fixture. Job BUGGY được cấu hình `continue-on-error: true`, vì vậy các lỗi regression không làm CI tổng thể thất bại.

Lưu ý: Các job PROD đều PASS ở cấp độ tổng thể. Tuy nhiên, không kết luận mọi test riêng lẻ đều PASS trên PROD nếu chưa đối chiếu kết quả từng test tương ứng.

Các trường hợp trong báo cáo ban đầu đã được tái hiện thủ công trên BUGGY. Riêng trường hợp API `POST /carts` được chuyển sang mục Không tính vì đây là khác biệt môi trường.

---

## 2. Danh sách bug chính thức

| Code | Feature | Title | Severity | Detected by |
|---|---|---|---|---|
| BUG-001 | Tìm kiếm sản phẩm qua API | Kết quả tìm `wrench` có sản phẩm không khớp từ khóa | Trung bình | `test_search_api_returns_only_matching_names[wrench]` |
| BUG-003 | Tính giá giỏ hàng | Giá dòng hàng bằng 0 khi số lượng là 2 | Cao | `test_cart_line_price_equals_unit_price_times_quantity` |
| BUG-004 | Điều hướng giỏ hàng | Thiếu nút tiếp tục mua sắm | Trung bình | `test_cart_continue_shopping_returns_to_home` |
| BUG-005 | Kiểm tra dữ liệu đăng nhập | Form đăng nhập rỗng không hiện lỗi bắt buộc | Trung bình | `test_login_empty_form_shows_required_errors` |
| BUG-006 | Trạng thái catalog rỗng | Danh sách sản phẩm rỗng không có thông báo | Trung bình | `test_home_with_empty_product_list_shows_no_results` |

**Tổng số bug chính thức: 5.**

---

## 3. Chi tiết bug

### BUG-001

- **Code:** BUG-001
- **Feature:** Tìm kiếm sản phẩm qua API
- **Title:** Kết quả tìm `wrench` có sản phẩm không khớp từ khóa
- **Severity:** Trung bình
- **Detected by:** `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[wrench]`
- **Environment:** BUGGY (`sprint5-with-bugs`), API `http://localhost:8091`, CI run #46913537266; test gọi API bằng `APIRequestContext`, không chạy qua trình duyệt.
- **Steps to reproduce:**
  1. Gửi `GET /products/search?q=wrench` đến API BUGGY.
  2. Kiểm tra tên sản phẩm trong trường `data` của response.
- **Expected:** Tên mọi sản phẩm trả về đều chứa `wrench`, không phân biệt chữ hoa/thường.
- **Actual:** API trả về `Adjustable Wrench`, `Angled Spanner`, `Phillips Screwdriver`, `Circular Saw`; ba tên sau không chứa `wrench`.
- **Evidence:** Artifact `report-buggy`, trace `test-results/tests-api-test-products-api-py-test-search-api-returns-only-matching-names-wrench/trace.zip`. Test API không tạo screenshot.
- **Notes:** Artifact không có screenshot cho test API. Không tạo ảnh thay thế.

### BUG-003

- **Code:** BUG-003
- **Feature:** Tính giá giỏ hàng
- **Title:** Giá dòng hàng bằng 0 khi số lượng là 2
- **Severity:** Cao
- **Detected by:** `tests/ui/test_cart.py::test_cart_line_price_equals_unit_price_times_quantity[chromium]`
- **Environment:** BUGGY (`sprint5-with-bugs`), Chromium, `http://localhost:4200/#/checkout`, CI run #46913537266.
- **Steps to reproduce:**
  1. Mở catalog và chọn sản phẩm `Hammer`.
  2. Đặt số lượng là 2 rồi thêm sản phẩm vào giỏ.
  3. Mở trang giỏ hàng.
- **Expected:** Đơn giá `$12.58` nhân số lượng 2 cho giá dòng hàng `$25.16`.
- **Actual:** Trang hiển thị đơn giá `$12.58`, số lượng `2`, nhưng giá dòng hàng `$00.00`. Tổng giỏ hàng hiển thị `$25.16`.
- **Evidence:** Screenshot [screenshots/BUG-003.png](screenshots/BUG-003.png); artifact `report-buggy`, trace `test-results/tests-ui-test-products-py-test-cart-line-price-equals-unit-price-times-quantity-chromium/trace.zip`.
- **Notes:** Cùng test còn so sánh tổng giỏ hàng với tổng các dòng; test dừng ở assertion giá dòng hàng bằng 0.

### BUG-004

- **Code:** BUG-004
- **Feature:** Điều hướng giỏ hàng
- **Title:** Thiếu nút tiếp tục mua sắm
- **Severity:** Trung bình
- **Detected by:** `tests/ui/test_cart.py::test_cart_continue_shopping_returns_to_home[chromium]`
- **Environment:** BUGGY (`sprint5-with-bugs`), Chromium, `http://localhost:4200/#/checkout`, CI run #46913537266.
- **Steps to reproduce:**
  1. Thêm `Hammer` vào giỏ hàng.
  2. Mở trang giỏ hàng.
  3. Tìm và nhấn nút tiếp tục mua sắm.
- **Expected:** Có nút tiếp tục mua sắm; khi nhấn, trang quay lại catalog.
- **Actual:** Screenshot có nút `Proceed to checkout` nhưng không có nút tiếp tục mua sắm. Locator `data-test="continue-shopping"` timeout sau 30 giây.
- **Evidence:** Screenshot [screenshots/BUG-004.png](screenshots/BUG-004.png); artifact `report-buggy`, trace `test-results/tests-ui-test-products-py-test-cart-continue-shopping-returns-to-home-chromium/trace.zip`.
- **Notes:** Không có test đỏ nào khác trong artifact chỉ ra nút giỏ hàng bị thiếu.

### BUG-005

- **Code:** BUG-005
- **Feature:** Kiểm tra dữ liệu đăng nhập
- **Title:** Form đăng nhập rỗng không hiện lỗi bắt buộc
- **Severity:** Trung bình
- **Detected by:** `tests/ui/test_auth.py::test_login_empty_form_shows_required_errors[chromium]`
- **Environment:** BUGGY (`sprint5-with-bugs`), Chromium, `http://localhost:4200/#/auth/login`, CI run #46913537266.
- **Steps to reproduce:**
  1. Mở trang đăng nhập.
  2. Để trống email và mật khẩu.
  3. Nhấn Login.
- **Expected:** Hiện lỗi bắt buộc cho email và mật khẩu.
- **Actual:** Hai trường vẫn trống nhưng trang hiện `Invalid email or password`; không hiện lỗi bắt buộc cho từng trường.
- **Evidence:** Screenshot [screenshots/BUG-005.png](screenshots/BUG-005.png); artifact `report-buggy`, trace `test-results/tests-ui-test-products-py-test-login-empty-form-shows-required-errors-chromium/trace.zip`.
- **Notes:** Thành viên khác đã tái hiện lỗi này thành công khi kiểm thử thủ công (PASS).

### BUG-006

- **Code:** BUG-006
- **Feature:** Trạng thái catalog rỗng
- **Title:** Danh sách sản phẩm rỗng không có thông báo
- **Severity:** Trung bình
- **Detected by:** `tests/ui/test_network.py::test_home_with_empty_product_list_shows_no_results[chromium]`
- **Environment:** BUGGY (`sprint5-with-bugs`), Chromium, `http://localhost:4200/#/`, CI run #46913537266.
- **Steps to reproduce:**
  1. Mở catalog.
  2. Trả về HTTP 200 với trang sản phẩm rỗng (`data: []`, `total: 0`).
  3. Kiểm tra khu vực danh sách sản phẩm.
- **Expected:** Catalog thông báo không tìm thấy sản phẩm và không hiển thị thẻ sản phẩm.
- **Actual:** Trace ghi nhận response HTTP 200 có danh sách rỗng. Screenshot không có thẻ sản phẩm và không có thông báo trạng thái rỗng trong khu vực kết quả.
- **Evidence:** Screenshot [screenshots/BUG-006.png](screenshots/BUG-006.png); artifact `report-buggy`, trace `test-results/tests-ui-test-network-py-test-home-with-empty-product-list-shows-no-results-chromium/trace.zip`.
- **Notes:** Khác với tìm kiếm không có kết quả, nơi phiên bản BUGGY hiển thị `0 products found`. Các test tìm kiếm không có kết quả bị đỏ do yêu cầu câu chữ cụ thể, không tính thêm là bug.

## Không tính

- `tests/api/test_carts_api.py::test_cart_add_product_quantity_two_is_stored`: API BUGGY trả HTTP 404 khi gọi `POST /carts`, lỗi xảy ra trong fixture `new_cart` trước khi test chạy. Đây là khác biệt endpoint/API giữa môi trường BUGGY và PROD, không đủ cơ sở ghi nhận là defect của chức năng giỏ hàng.
- `tests/bdd/test_product_search.py::test_search_for_a_product_that_does_not_exist` và `tests/ui/test_search.py::test_search_unknown_keyword_shows_no_results_message[chromium]`: trang hiển thị `0 products found for 'zzz-no-such-tool'`; test yêu cầu đúng câu `There are no products found.` Trạng thái không có kết quả vẫn được hiển thị.
- `tests/ui/test_filter.py::test_price_slider_filters_products[chromium]`: test yêu cầu HTTP method `QUERY`, trong khi code Page Object ghi BUGGY gọi `GET /products?...`; đây là khác biệt được ghi nhận giữa PROD và BUGGY.
- `tests/ui/test_contact_account.py::test_contact_accepts_empty_attachment[chromium]`: screenshot có lỗi subject bắt buộc và message tối thiểu 50 ký tự; nội dung test cung cấp ngắn hơn 50 ký tự. Locator `get_by_role("alert")` cũng khớp nhiều alert. Chưa thể kết luận hành vi file đính kèm.
- `tests/ui/test_contact_account.py::test_logged_in_page_shows_user_menu[chromium]`: cần xác minh thủ công tài khoản API và trạng thái đăng nhập; chưa biết nguyên nhân nên không tính là bug riêng.
- `tests/ui/test_navigation.py::test_footer_github_link_opens_new_tab[chromium]`: locator yêu cầu thẻ `footer a` với href cụ thể rồi timeout; ảnh khác cho thấy có link GitHub ở chân trang. Chưa đủ bằng chứng kết luận link bị hỏng.

Không có test đỏ nào khác được phân loại là website chậm. Timeout của Continue Shopping được tính ở BUG-004 vì screenshot cho thấy nút không có trên trang.
