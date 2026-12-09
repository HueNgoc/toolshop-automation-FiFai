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

Để xác nhận một bug theo tiêu chí so sánh hồi quy của dự án, cần có:

- Test PASS trên PROD và FAIL trên BUGGY.
- Có bằng chứng kiểm thử.
- Có đối chiếu Expected và Actual.
- Nhiều test cùng phát hiện một nguyên nhân gốc chỉ được tính là một bug.

Artifact đang có chỉ xác nhận PROD PASS ở cấp độ job, chưa có kết quả PROD theo từng test được liệt kê bên dưới. Vì vậy danh sách này được trình bày là các phát hiện trên BUGGY đang theo dõi, không khẳng định cả 9 mục đã đáp ứng tiêu chí so sánh PROD PASS / BUGGY FAIL. Mức độ bằng chứng của từng phát hiện được ghi riêng ở bảng trạng thái.

Kết quả CI run #19:

- Chromium: PASS.
- Firefox: PASS.
- WebKit: PASS.
- BUGGY regression: có test thất bại, đúng mục đích của job kiểm thử phiên bản BUGGY.

Kết quả job BUGGY trong run #19: 17 test thất bại, 27 test thành công và 1 lỗi ở bước setup/fixture. Job BUGGY được cấu hình `continue-on-error: true`, vì vậy các lỗi regression không làm CI tổng thể thất bại.

Lưu ý: Các job PROD đều PASS ở cấp độ tổng thể. Tuy nhiên, không kết luận mọi test riêng lẻ đều PASS trên PROD nếu chưa đối chiếu kết quả từng test tương ứng.

Các trường hợp trong báo cáo ban đầu đã được tái hiện thủ công trên BUGGY. Riêng trường hợp API `POST /carts` được chuyển sang mục Không tính vì đây là khác biệt môi trường.

---

## 2. Danh sách phát hiện trên BUGGY đang theo dõi

| Code | Feature | Title | Severity | Detected by |
|---|---|---|---|---|
| BUG-001 | Tìm kiếm sản phẩm qua API | Kết quả tìm `wrench` có sản phẩm không khớp từ khóa | Trung bình | `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[wrench]` |
| BUG-002 | Tính giá giỏ hàng | Giá dòng hàng bằng 0 khi số lượng là 2 | Cao | `tests/ui/test_cart.py::test_cart_line_price_equals_unit_price_times_quantity[chromium]` |
| BUG-003 | Kiểm tra dữ liệu đăng nhập | Form đăng nhập rỗng không hiện lỗi bắt buộc | Trung bình | `tests/ui/test_auth.py::test_login_empty_form_shows_required_errors[chromium]` |
| BUG-004 | Trạng thái catalog rỗng | Danh sách sản phẩm rỗng không có thông báo | Trung bình | `tests/ui/test_network.py::test_home_with_empty_product_list_shows_no_results[chromium]` |
| BUG-005 | Bộ lọc giá | Sản phẩm vượt quá mức giá đã chọn vẫn xuất hiện | Trung bình | `tests/ui/test_filter.py::test_price_slider_max_20_shows_only_products_up_to_20` |
| BUG-006 | Form Contact | Hiển thị lỗi Subject is required dù đã chọn Subject | Trung bình | Cần xác minh thủ công; hiện tượng xuất hiện trong `tests/ui/test_contact_account.py::test_contact_attachment_with_content_is_rejected` |
| BUG-007 | Giao diện điều hướng | Tên menu hiển thị sai thành `Contakt` | Thấp | `tests/ui/test_navigation.py::test_header_labels_are_spelled_correctly[chromium]` |
| BUG-008 | Thêm sản phẩm vào giỏ | Hiển thị thông báo lỗi dù sản phẩm đã được thêm thành công vào giỏ | Trung bình | `tests/ui/test_product.py::test_product_add_to_cart_shows_success_message[chromium]` |
| BUG-009 | API đăng ký | Response đăng ký có chứa trường `password` | Cao | `tests/api/test_users_api.py::test_register_response_does_not_expose_password` |

**Tổng số phát hiện đang theo dõi: 9** (7 mục có bằng chứng đầy đủ trên BUGGY, 2 mục có bằng chứng một phần và cần xác minh).

---

## 3. Chi tiết bug

### BUG-001

- **Code:** BUG-001
- **Feature:** Tìm kiếm sản phẩm qua API
- **Title:** Kết quả tìm `wrench` có sản phẩm không khớp từ khóa
- **Severity:** Trung bình
- **Detected by:** `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[wrench]`
- **Environment / precondition:** API BUGGY (`http://localhost:8091`), CI run #48093881872; gửi truy vấn `wrench` bằng `APIRequestContext`.
- **Steps to reproduce:**
  1. Gửi `GET /products/search?q=wrench` đến API BUGGY.
  2. Kiểm tra tên sản phẩm trong trường `data` của response.
- **Expected Result:** Tên mọi sản phẩm trả về đều chứa `wrench`, không phân biệt chữ hoa/thường.
- **Actual Result:** API trả về `Adjustable Wrench`, `Angled Spanner`, `Phillips Screwdriver`, `Circular Saw`; ba tên sau không chứa `wrench`.
- **Test case:** `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[wrench]`.
- **Evidence:** Trace [API search trace](screenshots/tests-api-test-products-api-py-test-search-api-returns-only-matching-names-wrench/trace.zip), artifact `report-buggy` run #48093881872. Test API không tạo screenshot.
- **Notes:** Response HTTP 200 và response body trong trace xác nhận bốn sản phẩm nêu trên. Không có kết quả PROD theo từng test trong artifact hiện có.

### BUG-002

- **Code:** BUG-002
- **Feature:** Tính giá giỏ hàng
- **Title:** Giá dòng hàng bằng 0 khi số lượng là 2
- **Severity:** Cao
- **Detected by:** `tests/ui/test_cart.py::test_cart_line_price_equals_unit_price_times_quantity[chromium]`
- **Environment / precondition:** BUGGY, Chromium, `http://localhost:4200/#/checkout`, CI run #48093881872; giỏ có Combination Pliers số lượng 2.
- **Steps to reproduce:**
  1. Mở catalog và chọn sản phẩm `Combination Pliers`.
  2. Đặt số lượng là 2 rồi thêm sản phẩm vào giỏ.
  3. Mở trang giỏ hàng.
- **Expected Result:** Đơn giá `$14.15` nhân số lượng 2 cho giá dòng hàng `$28.30`.
- **Actual Result:** Screenshot và trace cùng lần chạy ghi nhận Combination Pliers, đơn giá `$14.15`, số lượng `2`, giá dòng hàng `$00.00` và tổng giỏ hàng `$28.30`.
- **Test case:** `tests/ui/test_cart.py::test_cart_line_price_equals_unit_price_times_quantity[chromium]`.
- **Evidence:** Screenshot [BUG-002.png](screenshots/BUG-002.png); trace [cart line price trace](screenshots/tests-ui-test-cart-py-test-cart-line-price-equals-unit-price-times-quantity-chromium/trace.zip), artifact `report-buggy` run #48093881872.
- **Notes:** Test dừng ở assertion giá dòng hàng bằng 0. Screenshot còn có toast `Oeps, something went wrong.`; BUG-002 được ghi nhận theo lỗi giá dòng hàng, không dùng toast đó làm bằng chứng cho BUG-002.

### BUG-003

- **Code:** BUG-003
- **Feature:** Kiểm tra dữ liệu đăng nhập
- **Title:** Form đăng nhập rỗng không hiện lỗi bắt buộc
- **Severity:** Trung bình
- **Detected by:** `tests/ui/test_auth.py::test_login_empty_form_shows_required_errors[chromium]`
- **Environment / precondition:** BUGGY, Chromium, `http://localhost:4200/#/auth/login`, CI run #48093881872; email và mật khẩu để trống.
- **Steps to reproduce:**
  1. Mở trang đăng nhập.
  2. Để trống email và mật khẩu.
  3. Nhấn Login.
- **Expected Result:** Hiện lỗi bắt buộc cho email và mật khẩu.
- **Actual Result:** Hai trường vẫn trống nhưng trang hiện `Invalid email or password`; không hiện lỗi bắt buộc cho từng trường.
- **Test case:** `tests/ui/test_auth.py::test_login_empty_form_shows_required_errors[chromium]`.
- **Evidence:** Screenshot [BUG-003.png](screenshots/BUG-003.png); trace [empty login trace](screenshots/tests-ui-test-auth-py-test-login-empty-form-shows-required-errors-chromium/trace.zip), artifact `report-buggy` run #48093881872.
- **Notes:** Thành viên khác đã tái hiện lỗi này thành công khi kiểm thử thủ công (PASS).

### BUG-004

- **Code:** BUG-004
- **Feature:** Trạng thái catalog rỗng
- **Title:** Danh sách sản phẩm rỗng không có thông báo
- **Severity:** Trung bình
- **Detected by:** `tests/ui/test_network.py::test_home_with_empty_product_list_shows_no_results[chromium]`
- **Environment / precondition:** BUGGY, Chromium, `http://localhost:4200/#/`, CI run #48093881872; catalog API trả HTTP 200 với `data: []`, `total: 0`.
- **Steps to reproduce:**
  1. Mở catalog.
  2. Trả về HTTP 200 với trang sản phẩm rỗng (`data: []`, `total: 0`).
  3. Kiểm tra khu vực danh sách sản phẩm.
- **Expected Result:** Catalog thông báo không tìm thấy sản phẩm và không hiển thị thẻ sản phẩm.
- **Actual Result:** Trace ghi nhận response HTTP 200 có danh sách rỗng. Screenshot không có thẻ sản phẩm và không có thông báo trạng thái rỗng trong khu vực kết quả.
- **Test case:** `tests/ui/test_network.py::test_home_with_empty_product_list_shows_no_results[chromium]`.
- **Evidence:** Screenshot [BUG-004.png](screenshots/BUG-004.png) và trace local [test-results trace](screenshots/BUG-004/test-results-trace.zip) là bằng chứng local đã lưu trước đó; trace ghi nhận URL BUGGY, mock danh sách rỗng HTTP 200 và assertion thông báo không có sản phẩm bị fail. Trace CI [empty catalog CI trace](screenshots/tests-ui-test-network-py-test-home-with-empty-product-list-shows-no-results-chromium/trace.zip) là artifact riêng của CI run #48093881872 ngày 08/12/2026. Không có file screenshot/trace mới của lần chạy lại 09/12 được dẫn ở đây.
- **Notes:** Kết quả chạy lại local trên BUGGY ngày 09/12/2026: test FAIL; mock API trả HTTP 200 với `data: []`, không có product cards và không xuất hiện thông báo `There are no products found.` hoặc empty-state message. Đây là kết quả tái hiện lỗi, không phải lỗi môi trường. Kết quả này được phân biệt với artifact CI ngày 08/12. Khác với tìm kiếm không có kết quả, nơi BUGGY hiển thị `0 products found`; các test tìm kiếm đỏ do yêu cầu câu chữ cụ thể không được tính thêm là bug.

### BUG-005

- **Code:** BUG-005
- **Feature:** Bộ lọc giá
- **Title:** Sản phẩm vượt quá mức giá đã chọn vẫn xuất hiện
- **Severity:** Trung bình
- **Environment / precondition:** BUGGY, Chromium, trang danh sách sản phẩm; price slider được đặt ở mức tối đa 20, CI run #48093881872.
- **Steps to reproduce:**
  1. Mở trang danh sách sản phẩm.
  2. Điều chỉnh thanh trượt giá đến mức 20.
  3. Kiểm tra danh sách sản phẩm hiển thị.
- **Expected Result:** Chỉ hiển thị sản phẩm có giá không vượt quá mức giá đã chọn.
- **Actual Result:** Sản phẩm có giá `48.41` vẫn xuất hiện dù mức giá tối đa được chọn là 20.
- **Test case:** `tests/ui/test_filter.py::test_price_slider_max_20_shows_only_products_up_to_20`.
- **Evidence:** Screenshot [BUG-005.png](screenshots/BUG-005.png) cho thấy slider ở mức 20; trace [price filter trace](screenshots/tests-ui-test-filter-py-test-price-slider-max-20-shows-only-products-up-to-20-chromium/trace.zip) có cùng snapshot ghi nhận slider tối đa `20` và giá sản phẩm `$48.41`, artifact `report-buggy` CI run #48093881872 ngày 08/12/2026. Screenshot một mình không cho thấy giá sản phẩm do phần giá nằm ngoài khung ảnh. Chưa tìm thấy screenshot/trace riêng của lần chạy lại local ngày 09/12 trong workspace; không gán liên kết artifact CI này cho lần chạy lại.
- **Notes:** Kết quả chạy lại local trên BUGGY ngày 09/12/2026: test FAIL; slider có `aria-valuenow = 20`, danh sách vẫn có sản phẩm giá `$48.41`, và assertion yêu cầu mọi giá không vượt quá 20 thất bại.

### BUG-006

- **Code:** BUG-006
- **Feature:** Form Contact
- **Title:** Hiển thị lỗi Subject is required dù đã chọn Subject
- **Severity:** Trung bình
- **Environment / precondition:** BUGGY, Chromium, trang Contact; chọn Subject `webmaster`, điền các trường bắt buộc còn lại, CI run #48093881872.
- **Steps to reproduce:**
  1. Mở trang Contact.
  2. Chọn Subject.
  3. Điền các thông tin bắt buộc còn lại.
  4. Gửi biểu mẫu.
- **Expected Result:** Hệ thống ghi nhận Subject đã chọn và không hiển thị lỗi bắt buộc cho trường này.
- **Actual Result:** Trace ghi nhận thao tác chọn `webmaster` thành công; sau khi gửi form, trường Subject vẫn hiển thị lỗi `Subject is required`.
- **Test case:** `tests/ui/test_contact_account.py::test_contact_attachment_with_content_is_rejected` (lỗi Subject xuất hiện trong trace của test này; mục tiêu chính của test là kiểm tra file đính kèm).
- **Evidence:** Screenshot [BUG-006.png](screenshots/BUG-006.png); trace [contact attachment trace](screenshots/tests-ui-test-contact-account-py-test-contact-attachment-with-content-is-rejected-chromium/trace.zip), artifact `report-buggy` run #48093881872. Trace xác nhận lựa chọn Subject là `webmaster`.
- **Notes:** Test trên được viết để kiểm tra thông báo file đính kèm, không phải kiểm tra Subject. Screenshot và trace ghi nhận Subject `webmaster` cùng lỗi bắt buộc, nhưng chưa có test chuyên biệt; phân loại BUG-006 là bằng chứng một phần, cần xác minh thủ công bằng cách gửi form không đính kèm.

### BUG-007

- **Code:** BUG-007
- **Feature:** Giao diện điều hướng
- **Title:** Tên menu hiển thị sai thành Contakt
- **Severity:** Thấp
- **Environment / precondition:** BUGGY, Chromium, trang chủ, CI run #48093881872.
- **Steps to reproduce:**
  1. Mở trang chủ.
  2. Quan sát tên các mục trên thanh điều hướng.
- **Expected Result:** Tên menu hiển thị đúng là `Contact`.
- **Actual Result:** Trace ghi nhận locator `data-test="nav-contact"` trả về nhãn `Contakt`, không khớp kỳ vọng `Contact`.
- **Test case:** `tests/ui/test_navigation.py::test_header_labels_are_spelled_correctly[chromium]`.
- **Evidence:** Trace [header labels trace](screenshots/tests-ui-test-navigation-py-test-header-labels-are-spelled-correctly-chromium/trace.zip), artifact `report-buggy` run #48093881872.
- **Notes:** Screenshot `test-failed-1.png` cùng thư mục lại hiển thị `Contact`. Do ảnh và trace mâu thuẫn, không dùng ảnh này làm bằng chứng hình ảnh; cần nhóm xác minh trực tiếp trên BUGGY.

### BUG-008

- **Code:** BUG-008
- **Feature:** Thêm sản phẩm vào giỏ
- **Title:** Hiển thị thông báo lỗi dù sản phẩm đã được thêm thành công vào giỏ
- **Severity:** Trung bình
- **Detected by:** `tests/ui/test_product.py::test_product_add_to_cart_shows_success_message[chromium]`
- **Environment / precondition:** BUGGY, Chromium, sản phẩm Combination Pliers.
- **Steps to reproduce:**
  1. Mở trang BUGGY.
  2. Chọn sản phẩm Combination Pliers.
  3. Nhấn Add to cart.
  4. Quan sát thông báo và số lượng trên biểu tượng giỏ hàng.
- **Expected Result:** Sản phẩm được thêm vào giỏ và ứng dụng hiển thị thông báo `Product added to shopping cart.`.
- **Actual Result:** Sản phẩm được thêm thành công vào giỏ hàng, cart badge cập nhật thành `1`, nhưng ứng dụng hiển thị toast lỗi `Oeps, something went wrong.`.
- **Test case:** `tests/ui/test_product.py::test_product_add_to_cart_shows_success_message[chromium]`.
- **Evidence:**
  - Screenshot: [BUG-008.png](screenshots/BUG-008/BUG-008.png).
  - Playwright trace: [trace-buggy.zip](screenshots/BUG-008/trace-buggy.zip).
- **Evidence bổ sung — chạy lại ngày 09/12/2026:**
  - Screenshot: [BUG-008-rerun.png](screenshots/BUG-008/BUG-008-rerun.png). Ảnh xác nhận Combination Pliers giá `$14.15` và cart badge hiển thị `1`; ảnh không hiển thị toast.
  - Playwright trace: [trace-buggy-rerun.zip](screenshots/BUG-008/trace-buggy-rerun.zip). Trace ghi nhận toast lỗi `Oeps, something went wrong.`.
- **Evidence status:** Trace chạy lại xác nhận toast lỗi và badge `1` trong cùng snapshot sau thao tác Add to cart. Screenshot chạy lại xác nhận sản phẩm, giá và badge; screenshot không hiển thị toast.
- **Notes:** Test `test_product_add_quantity_three_updates_cart_badge` cũng tái hiện thông báo lỗi `Oeps, something went wrong.`. Trace ghi nhận cart badge `3`. Hai test cùng ghi nhận một lỗi, không tính thành hai bug riêng.

### BUG-009

- **Code:** BUG-009
- **Feature:** API đăng ký
- **Title:** Response đăng ký có chứa trường password
- **Severity:** Cao
- **Environment / precondition:** API BUGGY `http://localhost:8091`; gửi dữ liệu đăng ký hợp lệ, CI run #48093881872.
- **Steps to reproduce:**
  1. Gửi request đăng ký tài khoản hợp lệ đến API.
  2. Nhận response từ API.
  3. Kiểm tra các trường dữ liệu trong response.
- **Expected Result:** Response không chứa trường `password`.
- **Actual Result:** Response HTTP 201 có trường `password`. Giá trị trả về khác với mật khẩu plaintext trong request; giá trị trong response có dạng chuỗi hex 64 ký tự.
- **Test case:** `tests/api/test_users_api.py::test_register_response_does_not_expose_password`.
- **Evidence:** Trace [registration API trace](screenshots/tests-api-test-users-api-py-test-register-response-does-not-expose-password/trace.zip), artifact `report-buggy` run #48093881872; trace chứa request đăng ký và response HTTP 201.
- **Notes:** Giá trị `password` trong response khác plaintext gửi trong request và có dạng chuỗi hex 64 ký tự. Chưa xác định được ý nghĩa hoặc cách tạo giá trị này; không kết luận đó là plaintext, hash hay dữ liệu mã hóa. Không có screenshot vì đây là test API.

## Không tính

- `tests/api/test_carts_api.py::test_cart_add_product_quantity_two_is_stored`: API BUGGY trả HTTP 404 khi gọi `POST /carts`, lỗi xảy ra trong fixture `new_cart` trước khi test chạy. Đây là khác biệt endpoint/API giữa môi trường BUGGY và PROD, không đủ cơ sở ghi nhận là defect của chức năng giỏ hàng.
- `tests/bdd/test_product_search.py::test_search_for_a_product_that_does_not_exist` và `tests/ui/test_search.py::test_search_unknown_keyword_shows_no_results_message[chromium]`: trang hiển thị `0 products found for 'zzz-no-such-tool'`; test yêu cầu đúng câu `There are no products found.` Trạng thái không có kết quả vẫn được hiển thị.
- `tests/ui/test_contact_account.py::test_contact_attachment_with_content_is_rejected`: mục tiêu của test là xác minh file đính kèm không rỗng bị từ chối. Trace cho thấy form có lỗi Subject sau khi chọn `webmaster`, vì vậy test này không đủ để kết luận hành vi file đính kèm. Lỗi Subject được ghi riêng tại BUG-006.
- `tests/ui/test_contact_account.py::test_logged_in_page_shows_user_menu[chromium]`: cần xác minh thủ công tài khoản API và trạng thái đăng nhập; chưa biết nguyên nhân nên không tính là bug riêng.
- `tests/ui/test_navigation.py::test_footer_github_link_opens_new_tab[chromium]`: locator yêu cầu thẻ `footer a` với href cụ thể rồi timeout; ảnh khác cho thấy có link GitHub ở chân trang. Chưa đủ bằng chứng kết luận link bị hỏng.

Không có test đỏ nào khác được phân loại là website chậm. Timeout của Continue Shopping đã được loại khỏi danh sách bug chính thức.

## Trạng thái bằng chứng

“Đầy đủ trên BUGGY” nghĩa là bằng chứng hỗ trợ hiện tượng mô tả trên BUGGY; nhãn này không xác nhận điều kiện PASS trên PROD hoặc kết luận mọi khía cạnh nguyên nhân/ảnh hưởng đã được xác minh.

| BUG | Trạng thái | Cơ sở |
|---|---|---|
| BUG-001 | Đầy đủ trên BUGGY | API trace ghi response HTTP 200 và các sản phẩm không khớp truy vấn. |
| BUG-002 | Đầy đủ trên BUGGY | Screenshot và trace cùng lần chạy ghi Combination Pliers `$14.15`, số lượng `2`, dòng hàng `$00.00`, tổng `$28.30`. |
| BUG-003 | Đầy đủ trên BUGGY | Screenshot và trace ghi form trống cùng thông báo `Invalid email or password`. |
| BUG-004 | Đầy đủ trên BUGGY | Bằng chứng local đã lưu và kết quả chạy lại 09/12 cho thấy mock HTTP 200 với danh sách rỗng, không có product cards hoặc empty-state message. Artifact CI 08/12 được giữ riêng. Không có artifact mới của rerun được dẫn. |
| BUG-005 | Đầy đủ trên BUGGY | Rerun 09/12: slider `aria-valuenow = 20`, sản phẩm `$48.41`, assertion giới hạn giá thất bại. Screenshot/trace CI 08/12 được ghi riêng; chưa tìm thấy artifact riêng của rerun. |
| BUG-006 | Một phần; cần xác minh thủ công | Lỗi Subject sau khi chọn `webmaster` xuất hiện trong test attachment; chưa có test chuyên biệt gửi form không đính kèm. |
| BUG-007 | Một phần; cần xác minh thủ công | Trace ghi `Contakt`, nhưng screenshot cùng artifact hiển thị `Contact`. |
| BUG-008 | Đầy đủ trên BUGGY qua screenshot và trace chạy lại | Screenshot xác nhận Combination Pliers giá `$14.15` và badge `1`; trace xác nhận toast lỗi và badge `1`. Screenshot không hiển thị toast. |
| BUG-009 | Đầy đủ cho hiện tượng trên BUGGY | API trace xác nhận response đăng ký HTTP 201 có trường `password`; ý nghĩa giá trị chưa xác định. |

## Cần nhóm xác minh thủ công

- `docs/evidence_raw/` không có trong workspace hiện tại. Các trace và screenshot có sẵn dưới `docs/screenshots/`, nhưng không thể đối chiếu toàn bộ thư mục artifact gốc hoặc lọc/xóa file trong thư mục không tồn tại.
- BUG-007: trace ghi nhận nhãn `Contakt`, trong khi screenshot cùng artifact hiển thị `Contact`; mở trực tiếp BUGGY và kiểm tra nhãn menu để giải quyết mâu thuẫn.
- BUG-006: trace xác nhận lỗi với Subject `webmaster`, nhưng trace thuộc test attachment. Xác minh thủ công bằng cách chọn Subject, điền các trường bắt buộc, gửi form không đính kèm và kiểm tra lỗi Subject; chưa có test chuyên biệt hoặc kết quả xác minh độc lập.
- BUG-009: nếu cần xác định ý nghĩa của giá trị `password` trong response, cần kiểm tra hợp đồng API hoặc xác minh với nhóm phụ trách; hiện chỉ có thể kết luận response chứa giá trị hex khác plaintext request.
- Artifact hiện có không cung cấp đối chiếu kết quả PROD theo từng test case; không kết luận trạng thái PASS trên PROD từ trạng thái tổng thể job.
