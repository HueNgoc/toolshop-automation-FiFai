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
- PowerShell trên Windows hoặc Terminal (zsh/Bash) trên macOS. Để chạy `toolshop/start.sh` trên Windows, dùng Git Bash hoặc WSL.
- Docker Desktop/Compose chỉ cần cho stack Toolshop cục bộ.

### Cài dependencies

Chạy các lệnh từ thư mục gốc của repo.

#### Windows (PowerShell)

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
python -m pip install -r requirements.txt
python -m playwright install chromium firefox webkit
```

#### macOS (zsh/Bash)

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium firefox webkit
```

### Chạy PROD public

`conftest.py` ưu tiên biến môi trường của terminal rồi mới đọc `.env`. Nếu vừa chạy BUGGY bằng các lệnh bên dưới, hãy mở terminal mới và kích hoạt lại `.venv` trước khi chạy PROD.

Nếu chưa có `.env`, sao chép cấu hình PROD từ `.env.example`.

```powershell
Copy-Item .env.example .env
```

```bash
cp .env.example .env
```

Nếu đã có `.env`, kiểm tra ba giá trị PROD trong file.

```dotenv
BASE_URL=https://practicesoftwaretesting.com
API_URL=https://api.practicesoftwaretesting.com
ROUTE_PREFIX=
```

Với `.env` đã tạo từ trước, thêm `TEST_EXTERNAL_URL=https://example.com` để cung cấp URL mẫu cho test giả lập dữ liệu sản phẩm. Cả PROD và BUGGY đều dùng biến này.

Các lệnh chạy giống nhau trên Windows và macOS. `pytest` chạy toàn bộ suite trong `tests/`. `pytest -m smoke` chạy các test có marker `smoke`.

```text
pytest
pytest -m smoke
```

### Chạy BUGGY public

BUGGY dùng ba biến `BASE_URL`, `API_URL` và `ROUTE_PREFIX`. Đặt cả ba trong cùng terminal chạy pytest.

#### Windows (PowerShell)

```powershell
$env:BASE_URL = "https://with-bugs.practicesoftwaretesting.com"
$env:API_URL = "https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX = "/#"
pytest
```

#### macOS (zsh/Bash)

```bash
export BASE_URL="https://with-bugs.practicesoftwaretesting.com"
export API_URL="https://api-with-bugs.practicesoftwaretesting.com"
export ROUTE_PREFIX="/#"
pytest
```

Dùng `pytest -m smoke` trong cùng terminal để chỉ chạy smoke trên BUGGY. Job CI cho BUGGY dùng Chromium, đặt `continue-on-error: true` và tải lên artifact kể cả khi bước test thất bại.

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

### Vì sao chọn cấu hình chạy song song

| Ở đâu | Cấu hình | Vì sao |
|---|---|---|
| Máy cá nhân | `pytest -n 4` | Khi nhóm thử, tốc độ gần gấp đôi so với chạy tuần tự. Giới hạn ở 4 worker vì `-n auto` trên máy nhiều nhân có thể mở quá nhiều trình duyệt cùng lúc vào site công khai và gây `Page.goto: Timeout`. |
| CI, job `test` | `-n 2 --reruns 1` | Chạy 2 worker cho mỗi trình duyệt để chừa tài nguyên cho Toolshop đang chạy bằng Docker. Chạy lại một lần nếu test thất bại giúp giảm ảnh hưởng của lỗi mạng thoáng qua. Nếu cả hai lần đều thất bại, bước chạy test báo lỗi để nhóm kiểm tra. |
| CI, job `buggy` | `-n 2`, không rerun | Giữ 2 worker và lưu kết quả thất bại ngay lần chạy đầu để đối chiếu trace, ảnh chụp và báo cáo lỗi BUGGY. |

Cấu hình hai job được khai báo trong [workflow CI](.github/workflows/ci.yml).

## Bảng test case

Bảng gồm 45 test case. Mỗi bộ tham số của pytest và mỗi dòng `Examples` của BDD có một dòng riêng.

| ID | Chức năng | Mô tả | Các bước | Input data | Kết quả mong đợi |
|---|---|---|---|---|---|
| UI-SM-01 `test_search_keyword_shows_only_matching_products` | Tìm kiếm | Kiểm tra tìm kiếm theo từ khóa. | Mở catalog, tìm từ khóa và đọc chú thích cùng tên sản phẩm. | `pliers` | Tìm kiếm hoàn tất, chú thích chứa `pliers`, có kết quả và mọi tên chứa `pliers`. |
| UI-SM-02 `test_add_product_to_cart` | Giỏ hàng | Kiểm tra số lượng trên biểu tượng giỏ hàng. | Mở catalog, tìm và mở Claw Hammer, thêm 3 sản phẩm. | Từ khóa và sản phẩm `Claw Hammer`, số lượng 3 | Biểu tượng giỏ hàng hiển thị `3`. |
| UI-SM-03 `test_login_unknown_email_shows_invalid_credentials` | Đăng nhập | Đăng nhập với email không có tài khoản. | Mở form đăng nhập, nhập thông tin và gửi. | `nobody-here@example.com`, `Wrong-Password-123` | Hiện `Invalid email or password` và URL kết thúc bằng `/auth/login`. |
| UI-SM-04 `test_contact_empty_form_shows_required_errors` | Liên hệ | Kiểm tra lỗi bắt buộc khi gửi form trống. | Mở Contact và nhấn Send. | Form trống | Hiển thị cả `Subject is required` và `Message is required`. |
| UI-PR-01 `test_search_unknown_keyword_shows_no_results_message` | Tìm kiếm | Tìm từ khóa không có sản phẩm. | Mở catalog, tìm từ khóa và kiểm tra thông báo cùng số thẻ sản phẩm. | `zzz-no-such-tool` | Hiện `There are no products found.` và có 0 thẻ sản phẩm. |
| UI-PR-02a `test_sort_by_price_orders_products[price,asc]` | Sắp xếp | Sắp xếp theo giá tăng dần. | Mở catalog, chọn thứ tự giá và đọc danh sách giá sau khi sắp xếp. | `price,asc` | Danh sách giá theo thứ tự từ thấp đến cao. |
| UI-PR-02b `test_sort_by_price_orders_products[price,desc]` | Sắp xếp | Sắp xếp theo giá giảm dần. | Mở catalog, chọn thứ tự giá và đọc danh sách giá sau khi sắp xếp. | `price,desc` | Danh sách giá theo thứ tự từ cao đến thấp. |
| UI-PR-03 `test_filter_category_hammer_shows_only_hammers` | Bộ lọc danh mục | Lọc theo danh mục Hammer. | Mở catalog, chọn Hammer, chờ bộ lọc áp dụng và đọc tên kết quả. | Danh mục `Hammer` | Có kết quả và mọi tên chứa `hammer`. |
| UI-PR-04 `test_product_detail_shows_selected_product_name_and_price` | Chi tiết sản phẩm | Đối chiếu tên và giá với thẻ trong catalog. | Ghi lại tên và giá sản phẩm đầu tiên rồi mở trang chi tiết của sản phẩm đó. | Sản phẩm đầu tiên trong catalog | Tên khớp chính xác và giá khớp trong sai số cho phép. |
| UI-PR-05 `test_cart_line_price_equals_unit_price_times_quantity` | Giỏ hàng | Kiểm tra thành tiền và tổng giỏ hàng. | Mở Combination Pliers, ghi đơn giá, thêm 2 sản phẩm và mở giỏ. | `Combination Pliers`, số lượng 2 | Biểu tượng giỏ hiển thị `2`. Giỏ có một dòng, thành tiền bằng đơn giá × 2 và tổng giỏ bằng tổng thành tiền trong sai số cho phép. |
| UI-PR-06 `test_cart_continue_shopping_returns_to_product_list` | Giỏ hàng | Quay lại danh sách sản phẩm từ giỏ hàng. | Thêm Hammer, mở giỏ, xác nhận tên sản phẩm rồi nhấn Continue Shopping. | `Hammer`, số lượng 1 | Biểu tượng giỏ hiển thị `1`, giỏ có dòng đầu tiên mang tên `Hammer` và sản phẩm đầu tiên trong catalog hiển thị sau khi nhấn nút. |
| UI-PR-07 `test_login_empty_form_shows_required_errors` | Đăng nhập | Kiểm tra trường bắt buộc của form đăng nhập. | Mở trang đăng nhập và gửi form trống. | Email và mật khẩu trống | Trường email báo `Email is required` và trường mật khẩu báo `Password is required`. |
| UI-PR-08 `test_account_logged_in_user_sees_own_name` | Tài khoản | Kiểm tra tiêu đề trang và tên người dùng. | Dùng phiên đã đăng nhập, mở My account và đọc tiêu đề cùng menu tài khoản. | Phiên đăng nhập của tài khoản `QA Bot` | Tiêu đề là `My account` và menu tài khoản chứa `QA Bot`. |
| UI-PR-09 `test_price_slider_max_20_shows_only_products_up_to_20` | Bộ lọc giá | Giới hạn giá tối đa ở mức 20. | Mở catalog, nhấn PageDown 4 lần trên thanh trượt giá tối đa, đối chiếu tên và giá sản phẩm. | 4 lần PageDown, tên từ phản hồi API cuối | Thanh trượt có `aria-valuenow="20"`, tên sản phẩm khớp phản hồi cuối và danh sách có giá với mọi giá ≤ 20. |
| UI-PR-10 `test_contact_without_subject_shows_subject_required` | Liên hệ | Gửi form có nội dung nhưng thiếu chủ đề. | Mở Contact với tư cách khách, điền tên, email và nội dung rồi gửi. | `QA Bot`, `qa@example.com`, nội dung đủ dài, Subject trống | Hiện `Subject is required`. |
| UI-PR-11 `test_contact_attachment_with_content_is_rejected` | Liên hệ | Kiểm tra lỗi xác thực khi đính kèm tệp có nội dung. | Tạo tệp, điền form Contact, đính kèm tệp và gửi. | `note.txt` chứa `not empty`, tên `QA Bot`, email `qa@example.com`, chủ đề `webmaster`, nội dung đủ dài | Hiện lỗi `File should be empty.` |
| UI-PR-12 `test_footer_github_link_opens_in_new_tab` | Điều hướng | Kiểm tra liên kết GitHub ở footer. | Mở catalog, nhấn liên kết GitHub và kiểm tra cả hai tab. | Liên kết GitHub ở footer | Tab mới mở repo `github.com/testsmith-io/practice-software-testing`, tab ban đầu vẫn hiển thị sản phẩm đầu tiên. |
| UI-PR-13 `test_header_labels_are_spelled_correctly` | Điều hướng | Kiểm tra nhãn trên thanh đầu trang. | Mở catalog và đọc nhãn liên kết liên hệ cùng nút tìm kiếm. | Liên kết liên hệ và nút tìm kiếm | Nhãn lần lượt là `Contact` và `Search`. |
| UI-PR-14 `test_product_add_quantity_three_updates_cart_badge` | Chi tiết sản phẩm | Thêm 3 Claw Hammer và kiểm tra phản hồi. | Mở Claw Hammer, kiểm tra tên, đặt số lượng 3 rồi thêm vào giỏ. | `Claw Hammer`, số lượng 3 | Tên là `Claw Hammer`, thông báo chứa `Product added to shopping cart` và biểu tượng giỏ hiển thị `3`. |
| UI-PR-15 `test_product_add_to_cart_shows_success_message` | Chi tiết sản phẩm | Kiểm tra thông báo thêm vào giỏ thành công. | Mở Combination Pliers và thêm vào giỏ với số lượng mặc định. | `Combination Pliers`, số lượng mặc định | Thông báo đầu tiên là `Product added to shopping cart.`. |
| UI-PR-16 `test_catalogue_next_page_shows_other_products` | Phân trang | Kiểm tra sản phẩm đầu tiên thay đổi khi sang trang kế tiếp. | Đọc metadata của `GET /products?page=1`, ghi lại tên sản phẩm đầu tiên rồi nhấn Next. | Catalog có `total > per_page` | Tên sản phẩm đầu tiên ở trang kế tiếp khác tên ở trang đầu. |
| UI-NW-01 `test_home_without_images_still_lists_products` | Tải tài nguyên | Kiểm tra catalog khi ảnh bị chặn. | Chặn request ảnh, mở catalog và kiểm tra tên sản phẩm. | Ảnh PNG, JPG, JPEG, WebP, AVIF và SVG | Sản phẩm đầu tiên vẫn hiển thị tên và có ít nhất một request ảnh bị chặn. |
| UI-NW-02 `test_home_with_empty_product_list_shows_no_results` | Catalog rỗng | Kiểm tra trạng thái rỗng với API giả lập. | Giả lập phản hồi danh sách rỗng rồi mở catalog. | HTTP 200, `data: []`, `total: 0` | Hiện `There are no products found.` và có 0 thẻ sản phẩm. |
| UI-NW-03 `test_account_page_after_login` | Tài khoản | Kiểm tra URL và tiêu đề sau khi đăng nhập. | Dùng phiên đã đăng nhập và mở trang tài khoản bằng `AccountPage`. | Fixture `logged_in_page` | URL kết thúc bằng `/account` và tiêu đề là `My account`. |
| UI-NW-04 `test_home_displays_custom_mocked_product` | Dữ liệu catalog | Kiểm tra giao diện hiển thị sản phẩm từ API giả lập. | Giả lập API trả về một sản phẩm, mở catalog và đối chiếu tên cùng giá. | HTTP 200, `Mock Test Product`, giá `12.5` | Danh sách chỉ hiển thị `Mock Test Product` với giá `12.5`. |
| UI-NW-05 `test_home_when_product_api_fails_page_stays_usable` | Lỗi API catalog | Kiểm tra giao diện khi API sản phẩm gặp lỗi. | Giả lập API danh sách trả lỗi, mở catalog và kiểm tra ô tìm kiếm cùng số thẻ. | HTTP 500, body `{}` | Ô tìm kiếm vẫn nhập được và có 0 thẻ sản phẩm. |
| API-US-01 `test_register_empty_body_returns_422_with_field_errors` | API người dùng | Gửi yêu cầu đăng ký thiếu dữ liệu. | Gửi `POST /users/register` và kiểm tra status cùng response JSON. | Body `{}` | HTTP 422, response có khóa lỗi `email` và `password`. |
| API-US-02 `test_users_me_with_token_returns_own_profile` | API người dùng | Đọc hồ sơ của tài khoản đã xác thực. | Đăng ký và đăng nhập qua fixture, gửi `GET /users/me` kèm bearer token. | Token và email của người dùng do fixture tạo | HTTP 200, email trong response khớp email đăng ký. |
| API-US-03 `test_register_response_does_not_expose_password` | API người dùng | Kiểm tra dữ liệu trả về khi đăng ký thành công. | Tạo thông tin tài khoản và gọi `POST /users/register` qua helper `register_user`. | Email mới, mật khẩu sinh tự động và hồ sơ `QA Bot` | HTTP 201, email trả về khớp email đã gửi và response không có trường `password`. |
| API-US-04 `test_login_with_own_account_returns_bearer_token` | API đăng nhập | Lấy token bằng tài khoản kiểm thử đã đăng ký. | Gửi `POST /users/login` bằng thông tin từ fixture `test_user`. | Email và mật khẩu của `test_user` | HTTP 200, `access_token` có giá trị và `token_type` là `bearer` khi trường này có mặt, bỏ qua hoa thường. |
| API-PR-01 `test_products_first_page_has_pagination_and_product_shape` | API sản phẩm | Kiểm tra cấu trúc trang đầu của catalog. | Gửi `GET /products?page=1` rồi kiểm tra phân trang và từng sản phẩm. | `page=1` | HTTP 200, có `current_page`, `data`, `per_page`, `total`, `last_page`. Số sản phẩm lớn hơn 0 và không vượt `per_page`. Mỗi sản phẩm có ID chuỗi hoặc số nguyên, tên khác rỗng và giá số dương. |
| API-PR-02a `test_search_api_returns_only_matching_names[pliers]` | API tìm kiếm | Tìm sản phẩm có tên chứa pliers. | Gửi `GET /products/search?q=pliers` và kiểm tra tên trả về. | `pliers` từ `data/search_keywords.json` | HTTP 200, có kết quả và mọi tên chứa `pliers` khi chuyển sang chữ thường. |
| API-PR-02b `test_search_api_returns_only_matching_names[hammer]` | API tìm kiếm | Tìm sản phẩm có tên chứa hammer. | Gửi `GET /products/search?q=hammer` và kiểm tra tên trả về. | `hammer` từ `data/search_keywords.json` | HTTP 200, có kết quả và mọi tên chứa `hammer` khi chuyển sang chữ thường. |
| API-PR-02c `test_search_api_returns_only_matching_names[saw]` | API tìm kiếm | Tìm sản phẩm có tên chứa saw. | Gửi `GET /products/search?q=saw` và kiểm tra tên trả về. | `saw` từ `data/search_keywords.json` | HTTP 200, có kết quả và mọi tên chứa `saw` khi chuyển sang chữ thường. |
| API-PR-02d `test_search_api_returns_only_matching_names[wrench]` | API tìm kiếm | Tìm sản phẩm có tên chứa wrench. | Gửi `GET /products/search?q=wrench` và kiểm tra tên trả về. | `wrench` từ `data/search_keywords.json` | HTTP 200, có kết quả và mọi tên chứa `wrench` khi chuyển sang chữ thường. |
| API-PR-03a `test_protected_or_missing_resource_returns_4xx[/users/me-401]` | API xác thực | Kiểm tra truy cập hồ sơ khi thiếu token. | Gửi `GET /users/me` không kèm token. | Request không có bearer token | HTTP 401. |
| API-PR-03b `test_protected_or_missing_resource_returns_4xx[/products/does-not-exist-404]` | API sản phẩm | Truy vấn sản phẩm không tồn tại. | Gửi `GET /products/does-not-exist`. | ID `does-not-exist` | HTTP 404. |
| API-PR-04 `test_status_endpoint_returns_toolshop` | API trạng thái | Kiểm tra API hoạt động và trả đúng tên ứng dụng. | Gửi `GET /status` rồi kiểm tra status và response JSON. | Endpoint `/status` | HTTP 200, `app_name` là `Toolshop` và `environment` là chuỗi có nội dung. |
| API-CA-01 `test_cart_add_product_quantity_two_is_stored` | API giỏ hàng | Kiểm tra giỏ lưu đúng sản phẩm và số lượng. | Tạo giỏ qua `POST /carts`, lấy sản phẩm đầu tiên từ `GET /products?page=1`, thêm sản phẩm qua `POST /carts/{id}` rồi đọc lại giỏ. | ID sản phẩm đầu tiên, `quantity=2` | Tạo giỏ trả HTTP 201, thêm sản phẩm thành công và giỏ có đúng một dòng với `quantity=2` cùng `product_id` khớp. |
| BDD-PR-01 `Search for existing products [pliers]` | Tìm kiếm (BDD) | Tìm sản phẩm có tên chứa pliers. | Mở catalog, tìm từ khóa, chờ tìm kiếm hoàn tất rồi đọc tên sản phẩm. | Từ khóa `pliers`, tên cần chứa `pliers` | Có kết quả hiển thị và mọi tên chứa `pliers`, bỏ qua hoa thường. |
| BDD-PR-02 `Search for existing products [hammer]` | Tìm kiếm (BDD) | Tìm sản phẩm có tên chứa hammer. | Mở catalog, tìm từ khóa, chờ tìm kiếm hoàn tất rồi đọc tên sản phẩm. | Từ khóa `hammer`, tên cần chứa `hammer` | Có kết quả hiển thị và mọi tên chứa `hammer`, bỏ qua hoa thường. |
| BDD-PR-03 `Search for existing products [saw]` | Tìm kiếm (BDD) | Tìm sản phẩm có tên chứa saw. | Mở catalog, tìm từ khóa, chờ tìm kiếm hoàn tất rồi đọc tên sản phẩm. | Từ khóa `saw`, tên cần chứa `saw` | Có kết quả hiển thị và mọi tên chứa `saw`, bỏ qua hoa thường. |
| BDD-PR-04 `Search for a product that does not exist` | Tìm kiếm (BDD) | Kiểm tra kết quả khi từ khóa không khớp. | Mở catalog, tìm từ khóa, chờ kết quả rồi kiểm tra thông báo cùng số thẻ. | `zzz-no-such-tool` | Hiện `There are no products found.` và có 0 thẻ sản phẩm. |
| BDD-CA-01 `Add a product and verify cart calculations [pliers, Combination Pliers, 2]` | Giỏ hàng (BDD) | Kiểm tra tên, số lượng và phép tính khi mua 2 kìm. | Tìm từ khóa, mở Combination Pliers, ghi đơn giá, thêm 2 sản phẩm rồi mở giỏ. | `pliers`, `Combination Pliers`, số lượng 2 | Biểu tượng giỏ hiển thị `2`. Giỏ có một dòng `Combination Pliers` số lượng 2, thành tiền bằng đơn giá × 2 và tổng giỏ bằng tổng thành tiền trong sai số cho phép. |
| BDD-CA-02 `Add a product and verify cart calculations [hammer, Claw Hammer, 3]` | Giỏ hàng (BDD) | Kiểm tra tên, số lượng và phép tính khi mua 3 búa. | Tìm từ khóa, mở Claw Hammer, ghi đơn giá, thêm 3 sản phẩm rồi mở giỏ. | `hammer`, `Claw Hammer`, số lượng 3 | Biểu tượng giỏ hiển thị `3`. Giỏ có một dòng `Claw Hammer` số lượng 3, thành tiền bằng đơn giá × 3 và tổng giỏ bằng tổng thành tiền trong sai số cho phép. |


## Báo cáo lỗi BUGGY

- [Báo cáo lỗi Toolshop BUGGY (`docs/BUG_REPORT.md`)](docs/BUG_REPORT.md)
- [MANUAL_VERIFICATION.md](docs/MANUAL_VERIFICATION.md)

## Sử dụng AI

| Test | Công cụ | AI viết gì | Sai ở đâu | Nhóm sửa thành | Commit |
|---|---|---|---|---|---|
| `test_account_page_after_login` | Codex | [Bản nháp](docs/ai-drafts/test_account_page_after_login.py) dùng Page Object `AccountPage` và locator `account.title` có sẵn. Draft dùng `expect` của Playwright để chờ điều kiện. | Assertion `to_be_visible()` chỉ xác nhận tiêu đề hiển thị. URL và nội dung tiêu đề chưa được kiểm tra. | [Test sau khi sửa](tests/ui/test_network.py) kiểm tra URL kết thúc bằng `/account` và tiêu đề đúng bằng `My account`. | `feb52cc` (AI draft), `eb577d7` (sửa) |

Docstring của [`test_contact_account.py`](tests/ui/test_contact_account.py) nhắc đến một bài test Contact do AI viết. Lịch sử Git hiện có chưa xác định được test cụ thể, công cụ AI hoặc commit chứa bản nháp gốc của bài đó.
