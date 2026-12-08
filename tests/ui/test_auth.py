import re

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage


# B1.5
@pytest.mark.ui
def test_login_empty_form_shows_required_errors(page):
    """Goal: verify required field validation.
    Precondition: none.
    Expected: email and password required errors are displayed."""
    login = LoginPage(page).open()

    login.submit_button.click()

    expect(login.email_error).to_contain_text(
        "Email is required"
    )

    expect(login.password_error).to_contain_text(
        "Password is required"
    )


@pytest.mark.smoke
def test_login_invalid_email(page):
    """
    Mục tiêu: Kiểm tra chức năng đăng nhập với email không tồn tại.
    Điều kiện: Người dùng nhập email không tồn tại và mật khẩu bất kỳ.
    Kết quả mong đợi: Hiện Invalid email or password, URL vẫn kết thúc bằng /auth/login.
    """

    login_page = LoginPage(page)

    # Mở trang đăng nhập
    login_page.open()

    # Nhập email không tồn tại và mật khẩu bất kỳ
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
