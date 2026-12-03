# Toolshop Automation - FiFai

Tự động hóa kiểm thử UI, API và BDD cho Toolshop bằng Python, pytest và Playwright.

## CI

[![CI](https://github.com/HueNgoc/toolshop-automation-FiFai/actions/workflows/ci.yml/badge.svg)](https://github.com/HueNgoc/toolshop-automation-FiFai/actions)

## Kết quả CI

![CI xanh](docs/screenshots/ci-green.png)

## Trace Viewer

![Playwright Trace Viewer](docs/screenshots/trace-viewer.png)

## Phân công

| **Thành viên** | **Phần việc trong repo** |
|---|---|
| Phan Thị Khánh Ly | BDD, CI đa trình duyệt, README và minh chứng Sprint 2; kiểm thử BUGGY và báo cáo lỗi Sprint 3 |
| Lê Thị Ngọc Huệ | Framework, smoke test, test API/UI/route và các công việc Sprint 1, Sprint 2 |

## Cài đặt và chạy

### Yêu cầu

- Python 3.12.
- PowerShell trên Windows; Git Bash hoặc WSL để chạy `toolshop/start.sh` nếu dùng Docker.
- Docker Desktop/Compose chỉ cần cho stack Toolshop cục bộ.

### Cài dependencies

```powershell
py -3.12 -m venv .venv
```

Nếu máy không có Python Launcher `py` nhưng Python 3.12 đã có trong `PATH`, dùng trực tiếp:

```powershell
python --version
python -m venv .venv
```

Nếu `python` cũng không nằm trong `PATH`, gọi interpreter bằng đường dẫn cài đặt thực tế:

```powershell
& "C:\duong-dan-thuc-te\python.exe" --version
& "C:\duong-dan-thuc-te\python.exe" -m venv .venv
```

Thay `C:\duong-dan-thuc-te\python.exe` bằng đường dẫn Python 3.12 trên máy.

```powershell
.\.venv\Scripts\Activate.ps1
```

```powershell
python -m pip install -r requirements.txt
```

```powershell
python -m playwright install chromium firefox webkit
```

### Chạy PROD public

`BASE_URL`, `API_URL` và `ROUTE_PREFIX` được đọc trong `conftest.py`. Thiết lập biến môi trường trong PowerShell sẽ được ưu tiên hơn `.env`.

```powershell
$env:BASE_URL = "https://practicesoftwaretesting.com"
```

```powershell
$env:API_URL = "https://api.practicesoftwaretesting.com"
```

```powershell
$env:ROUTE_PREFIX = ""
```

```powershell
pytest --browser chromium
```

### Chạy BUGGY public

```powershell
$env:BASE_URL = "https://with-bugs.practicesoftwaretesting.com"
```

```powershell
$env:API_URL = "https://api-with-bugs.practicesoftwaretesting.com"
```

```powershell
$env:ROUTE_PREFIX = "/#"
```

```powershell
pytest --browser chromium
```

Lệnh pytest chạy toàn bộ suite trong `tests/`. BUGGY có thể làm test thất bại; trong CI, job này dùng Chromium, `continue-on-error: true` và upload artifact kể cả khi bước test lỗi.

### Stack Docker cục bộ (tùy chọn)

Compose chọn image theo `SPRINT` (`sprint5` cho PROD, `sprint5-with-bugs` cho BUGGY). `start.sh` khởi động container, nạp lại seed data và chờ UI/API tại localhost; trên Windows chạy bằng Git Bash hoặc WSL.

```powershell
$env:SPRINT = "sprint5"
```

```powershell
$env:BASE_URL = "http://localhost:4200"
```

```powershell
$env:API_URL = "http://localhost:8091"
```

```powershell
$env:ROUTE_PREFIX = ""
```

```powershell
bash toolshop/start.sh
```

Để chạy BUGGY cục bộ, đặt `$env:SPRINT = "sprint5-with-bugs"` và `$env:ROUTE_PREFIX = "/#"`; giữ hai URL localhost trên, sau đó chạy lại `bash toolshop/start.sh`.

## Test Cases

Bảng dưới đây phản ánh các test và dữ liệu được khai báo trong `tests/`. Những test tham số hóa được liệt kê theo từng trường hợp chạy.

| Test Case ID | Feature | Description | Steps | Test Data | Expected Result |
|---|---|---|---|---|---|
| UI-SM-01 `test_search_pliers` | Tìm kiếm | Tìm dụng cụ kìm. | Mở trang chủ; tìm `pliers`; đọc tên kết quả. | `pliers` | Có kết quả và mọi tên sản phẩm chứa `pliers`. |
| UI-SM-02 `test_add_product_to_cart` | Giỏ hàng | Thêm sản phẩm với số lượng 3. | Tìm/mở Claw Hammer; thêm 3 vào giỏ. | Claw Hammer; số lượng 3 | Badge giỏ hàng hiển thị `3`. |
| UI-SM-03 `test_login_invalid_email` | Đăng nhập | Đăng nhập với email không tồn tại. | Mở trang đăng nhập; gửi email/mật khẩu. | `nonexistent.20261110@example.com`; `AnyPassword123!` | Hiện `Invalid email or password`; URL vẫn kết thúc `/auth/login`. |
| UI-SM-04 `test_contact_form_empty` | Liên hệ | Gửi form liên hệ trống. | Mở Contact; nhấn Send khi chưa nhập dữ liệu. | Form trống | Hiện lỗi `Subject is required` và `Message is required`. |
| UI-PR-01 `test_search_unknown_keyword_shows_no_results_message` | Tìm kiếm | Tìm từ khóa không có sản phẩm. | Mở catalog; tìm từ khóa; kiểm tra thông báo và thẻ sản phẩm. | `zzz-no-such-tool` | Hiện `There are no products found.` và không có thẻ sản phẩm. |
| UI-PR-02a `test_sort_by_price_orders_products[price,asc]` | Sắp xếp | Sắp giá tăng dần. | Mở catalog; chọn sắp xếp; đọc giá. | `price,asc` | Danh sách giá bằng thứ tự tăng dần. |
| UI-PR-02b `test_sort_by_price_orders_products[price,desc]` | Sắp xếp | Sắp giá giảm dần. | Mở catalog; chọn sắp xếp; đọc giá. | `price,desc` | Danh sách giá bằng thứ tự giảm dần. |
| UI-PR-03 `test_filter_by_hammer_category_shows_only_hammers` | Bộ lọc | Lọc danh mục Hammer. | Mở catalog; chọn danh mục Hammer; kiểm tra tên sản phẩm. | Danh mục `Hammer` | Có đúng 7 sản phẩm; mọi tên chứa `hammer`. |
| UI-PR-04 `test_product_detail_shows_selected_product_name_and_price` | Chi tiết sản phẩm | Đối chiếu tên và giá trang chi tiết. | Lấy sản phẩm đầu tiên; mở chi tiết. | Sản phẩm đầu tiên trong catalog | Tên trùng khớp; giá xấp xỉ giá ở thẻ catalog. |
| UI-PR-05 `test_cart_line_price_equals_unit_price_times_quantity` | Giỏ hàng | Kiểm tra phép tính giá dòng hàng và tổng. | Mở Hammer; ghi đơn giá; thêm số lượng 2; mở giỏ. | Hammer; số lượng 2 | Một dòng hàng; giá dòng bằng đơn giá × 2; tổng bằng tổng các dòng. |
| UI-PR-06 `test_cart_continue_shopping_returns_to_home` | Giỏ hàng | Kiểm tra nút tiếp tục mua sắm. | Thêm Hammer; mở giỏ; nhấn Continue Shopping. | Hammer | Tên Hammer hiện trong giỏ trước thao tác; sau thao tác thấy danh sách catalog. |
| UI-PR-07 `test_login_empty_form_shows_required_errors` | Đăng nhập | Gửi form đăng nhập trống. | Mở trang đăng nhập; nhấn submit. | Email và mật khẩu trống | Email có lỗi `Email is required`; mật khẩu có lỗi `Password is required`. |
| UI-PR-08 `test_logged_in_page_shows_user_menu` | Tài khoản | Kiểm tra menu người dùng sau đăng nhập. | Sử dụng fixture đăng nhập; kiểm tra menu người dùng. | Tài khoản `QA Bot` do fixture tạo | Menu người dùng chứa `QA Bot`. |
| UI-PR-09 `test_price_slider_filters_products` | Bộ lọc giá | Giảm giới hạn giá tối đa và kiểm tra yêu cầu/kết quả. | Ghi giá trị max; giảm 1; kiểm tra request và giá sản phẩm. | Giới hạn mới `after = before - 1` | Assertion yêu cầu giá max giảm đúng 1; request được kiểm tra phải có method `QUERY` và payload `between=price,1,{int(after)}`; các giá hiển thị không vượt max. |
| UI-PR-10 `test_contact_accepts_empty_attachment` | Liên hệ/tệp đính kèm | Gửi form kèm tệp rỗng. | Điền form; đính kèm tệp rỗng; gửi. | `empty.txt` 0 byte; QA/Tester; `qa.tester@example.com`; subject `Customer service`; message `I am testing the empty file attachment feature.` | Success alert hiển thị. |
| UI-PR-11 `test_contact_rejects_non_empty_attachment` | Liên hệ/tệp đính kèm | Gửi form có đính kèm tệp chứa nội dung. | Điền form; đính kèm tệp; gửi. | `non_empty.txt` chứa `This file should be rejected.`; QA/Tester; `qa.tester@example.com`; subject `None`; message `I am testing the non-empty file attachment feature.` | Hiển thị thông báo validation đầu tiên của form. |
| UI-PR-12 `test_footer_github_link_opens_new_tab` | Liên kết ngoài | Mở liên kết GitHub ở tab mới. | Mở trang chủ; nhấn GitHub ở footer; kiểm tra URL tab mới. | URL khớp `https://github.com/` | Tab mới điều hướng đến URL GitHub. |
| UI-NW-01 `test_home_without_images_still_lists_products` | Tải tài nguyên | Chặn ảnh và kiểm tra catalog. | Chặn request ảnh; mở trang chủ. | Định dạng ảnh png/jpg/jpeg/webp/avif/svg | Tên sản phẩm vẫn hiển thị và có ít nhất một request ảnh bị chặn. |
| UI-NW-02 `test_home_with_empty_product_list_shows_no_results` | Catalog rỗng | Mock API danh sách rỗng. | Mock response danh sách sản phẩm; mở trang chủ. | HTTP 200; `data: []`; `total: 0` | Hiện `There are no products found.` và không có thẻ sản phẩm. |
| UI-NW-03 `test_account_page_after_login` | Tài khoản | Kiểm tra trang account sau đăng nhập. | Mở trang bằng `AccountPage`; kiểm tra URL và tiêu đề. | `logged_in_page` fixture | URL kết thúc bằng `/account`; tiêu đề chính xác là `My account`. |
| API-US-01 `test_register_empty_body_returns_422_with_field_errors` | API người dùng | Gửi request đăng ký rỗng. | POST `/users/register`; kiểm tra status và lỗi. | Body `{}` | HTTP 422; response có lỗi `email` và `password`. |
| API-US-02 `test_users_me_with_token_returns_own_profile` | API người dùng | Đọc hồ sơ bằng token hợp lệ. | Fixture đăng ký/đăng nhập; GET `/users/me` với bearer token. | Token và email do fixture tạo | HTTP 200; email response bằng email của user fixture. |
| API-PR-01 `test_products_first_page_has_pagination_and_product_shape` | API sản phẩm | Kiểm tra trang đầu và cấu trúc sản phẩm. | GET `/products?page=1`; kiểm tra phân trang và từng sản phẩm. | `page=1` | HTTP 200; có trường phân trang; số phần tử hợp lệ; sản phẩm có id, tên không rỗng, giá > 0. |
| API-PR-02a `test_search_api_returns_only_matching_names[pliers]` | API tìm kiếm | Tìm sản phẩm theo tên. | GET `/products/search?q=pliers`; kiểm tra tên trả về. | `pliers` từ `data/search_keywords.json` | HTTP 200; có kết quả; mọi tên chứa từ khóa cần khớp. |
| API-PR-02b `test_search_api_returns_only_matching_names[hammer]` | API tìm kiếm | Tìm sản phẩm theo tên. | GET `/products/search?q=hammer`; kiểm tra tên trả về. | `hammer` từ `data/search_keywords.json` | HTTP 200; có kết quả; mọi tên chứa từ khóa cần khớp. |
| API-PR-02c `test_search_api_returns_only_matching_names[saw]` | API tìm kiếm | Tìm sản phẩm theo tên. | GET `/products/search?q=saw`; kiểm tra tên trả về. | `saw` từ `data/search_keywords.json` | HTTP 200; có kết quả; mọi tên chứa từ khóa cần khớp. |
| API-PR-02d `test_search_api_returns_only_matching_names[wrench]` | API tìm kiếm | Tìm sản phẩm theo tên. | GET `/products/search?q=wrench`; kiểm tra tên trả về. | `wrench` từ `data/search_keywords.json` | HTTP 200; có kết quả; mọi tên chứa từ khóa cần khớp. |
| API-PR-03a `test_protected_or_missing_resource_returns_4xx[/users/me-401]` | API lỗi | Truy cập tài nguyên bảo vệ không token. | GET `/users/me` không kèm token. | Không có token | HTTP 401. |
| API-PR-03b `test_protected_or_missing_resource_returns_4xx[/products/does-not-exist-404]` | API lỗi | Truy cập sản phẩm không tồn tại. | GET `/products/does-not-exist`. | Đường dẫn sản phẩm không tồn tại | HTTP 404. |
| API-CA-01 `test_cart_add_product_quantity_two_is_stored` | API giỏ hàng | Tạo giỏ, thêm sản phẩm số lượng 2, đọc lại. | POST `/carts`; POST sản phẩm vào giỏ; GET giỏ. | Sản phẩm đầu tiên trang 1; quantity 2 | Có đúng một cart item, quantity 2 và product_id khớp. |
| BDD-PR-01 `Search for existing products: pliers` | Tìm kiếm (BDD) | Tìm sản phẩm bằng kịch bản BDD. | Mở catalog; tìm `pliers`; kiểm tra tên kết quả. | `pliers` | Có kết quả và mọi tên chứa `pliers`. |
| BDD-PR-02 `Search for existing products: hammer` | Tìm kiếm (BDD) | Tìm sản phẩm bằng kịch bản BDD. | Mở catalog; tìm `hammer`; kiểm tra tên kết quả. | `hammer` | Có kết quả và mọi tên chứa `hammer`. |
| BDD-PR-03 `Search for existing products: saw` | Tìm kiếm (BDD) | Tìm sản phẩm bằng kịch bản BDD. | Mở catalog; tìm `saw`; kiểm tra tên kết quả. | `saw` | Có kết quả và mọi tên chứa `saw`. |
| BDD-PR-04 `Search for a product that does not exist` | Tìm kiếm (BDD) | Tìm từ khóa không có sản phẩm. | Mở catalog; tìm từ khóa; kiểm tra thông báo và thẻ. | `zzz-no-such-tool` | Hiện `There are no products found.` và không có thẻ sản phẩm. |

**Ghi chú UI-PR-11:** Test hiện tại chỉ kiểm tra `contact.errors.first` hiển thị. Dữ liệu còn đặt `subject=None`, vì vậy assertion chưa xác nhận lỗi hiển thị bắt nguồn từ tệp đính kèm.

## Báo cáo lỗi BUGGY

- [BUG_REPORT.md](docs/BUG_REPORT.md)
- [MANUAL_VERIFICATION.md](docs/MANUAL_VERIFICATION.md)

## Sử dụng AI

| Test | Công cụ | AI viết gì | Sai ở đâu | Em sửa thành | Commit |
|---|---|---|---|---|---|
| `test_account_page_after_login` | Codex | Draft `docs/ai-drafts/test_account_page_after_login.py` mở `AccountPage` và chỉ kiểm tra `account.title` hiển thị. | Assertion chưa xác nhận URL `/account` hoặc nội dung tiêu đề `My account`; tiêu đề cũng trùng một phần với test user menu. | Sinh viên thêm kiểm tra URL và tiêu đề chính xác cho test này; tách `test_logged_in_page_shows_user_menu` để chỉ kiểm tra menu `QA Bot`. | Draft: `feb52cc`; commit review: chưa có. |

Theo kết quả được nhóm cung cấp, hai test sau review đều **PASS trên Chromium**. Chưa có mã commit cho phiên bản review trong Git history.
