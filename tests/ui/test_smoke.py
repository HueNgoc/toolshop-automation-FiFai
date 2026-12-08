
import re

import pytest
from playwright.sync_api import expect

from pages.contact_page import ContactPage
from pages.home_page import HomePage
from pages.login_page import LoginPage


@pytest.mark.ui
@pytest.mark.smoke
def test_search_pliers_returns_matching_products(page):
    """
    Mục tiêu: Kiểm tra chức năng tìm kiếm sản phẩm theo từ khóa.
    Điều kiện: Người dùng mở trang chủ và nhập từ khóa pliers.
    Kết quả mong đợi: Có sản phẩm được hiển thị và tất cả tên sản phẩm đều chứa pliers.
    """
    home_page = HomePage(page)

    # Mở trang chủ
    home_page.open()

    # Tìm kiếm sản phẩm
    home_page.search("pliers")

    # Chờ tìm kiếm hoàn tất
    expect(home_page.search_completed).to_be_visible()

    # Lấy danh sách tên sản phẩm
    product_names = home_page.product_names.all_inner_texts()

    # Kiểm tra có sản phẩm
    assert len(product_names) > 0, "Không tìm thấy sản phẩm!"

    # Kiểm tra tất cả sản phẩm đều chứa từ khóa pliers
    for name in product_names:
        assert "pliers" in name.lower(), (
            f"Sản phẩm không chứa từ khóa pliers: {name}"
        )


@pytest.mark.ui
@pytest.mark.smoke
def test_add_product_to_cart_updates_cart_quantity(page):
    """
    Mục tiêu: Kiểm tra chức năng thêm sản phẩm vào giỏ hàng.
    Điều kiện: Người dùng mở sản phẩm Claw Hammer và chọn số lượng 3.
    Kết quả mong đợi: Badge giỏ hàng hiển thị số lượng 3.
    """
    home_page = HomePage(page)

    # Mở trang chủ
    home_page.open()

    # Tìm kiếm sản phẩm Claw Hammer
    home_page.search("Claw Hammer")

    # Mở sản phẩm Claw Hammer
    product_page = home_page.open_product("Claw Hammer")

    # Thêm sản phẩm với số lượng 3
    product_page.add_to_cart(3)

    # Kiểm tra số lượng trên badge giỏ hàng
    expect(product_page.cart_quantity).to_have_text("3")


@pytest.mark.ui
@pytest.mark.smoke
def test_login_invalid_email_shows_error(page):
    """
    Mục tiêu: Kiểm tra chức năng đăng nhập với email không tồn tại.
    Điều kiện: Người dùng nhập email không tồn tại và mật khẩu bất kỳ.
    Kết quả mong đợi: Hiển thị thông báo Invalid email or password
    và người dùng vẫn ở trang đăng nhập.
    """
    login_page = LoginPage(page)

    # Mở trang đăng nhập
    login_page.open()

    # Nhập thông tin đăng nhập không hợp lệ
    login_page.login(
        "nonexistent.20261110@example.com",
        "AnyPassword123!"
    )

    # Kiểm tra thông báo lỗi
    expect(login_page.error).to_contain_text(
        "Invalid email or password"
    )

    # Kiểm tra URL vẫn ở trang đăng nhập
    expect(page).to_have_url(
        re.compile(r"/auth/login$")
    )


@pytest.mark.ui
@pytest.mark.smoke
def test_contact_empty_form_shows_required_errors(page):
    """
    Mục tiêu: Kiểm tra validation khi gửi form Contact trống.
    Điều kiện: Người dùng mở trang Contact và không nhập thông tin.
    Kết quả mong đợi: Hiển thị lỗi Subject is required và Message is required.
    """
    contact_page = ContactPage(page)

    # Mở trang Contact
    contact_page.open()

    # Gửi form khi chưa nhập thông tin
    contact_page.submit()

    # Kiểm tra lỗi Subject
    expect(contact_page.subject_error).to_be_visible()
    expect(contact_page.subject_error).to_contain_text(
        "Subject is required"
    )

    # Kiểm tra lỗi Message
    expect(contact_page.message_error).to_be_visible()
    expect(contact_page.message_error).to_contain_text(
        "Message is required"
    )
