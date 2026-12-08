import re

import pytest
from playwright.sync_api import expect

from pages.account_page import AccountPage
from pages.contact_page import ContactPage


# B2.12
@pytest.mark.ui
def test_logged_in_page_shows_user_menu(logged_in_page):
    """Goal: verify a previously authenticated user can access the account.
    Precondition: authentication state is saved in auth_state.
    Expected: account navigation displays QA Bot."""
    account = AccountPage(logged_in_page).open()

    expect(account.nav_menu).to_contain_text("QA Bot")


@pytest.mark.ui
@pytest.mark.smoke
def test_account_page_after_login(logged_in_page):
    account = AccountPage(logged_in_page).open()

    expect(logged_in_page).to_have_url(re.compile(r"/account$"))
    expect(account.title).to_have_text("My account")


@pytest.mark.smoke
def test_contact_form_empty(page):
    """
    Mục tiêu: Kiểm tra validation khi gửi form Contact trống.
    Điều kiện: Người dùng mở trang Contact và không nhập thông tin.
    Kết quả mong đợi: Hiện Subject is required và Message is required.
    """

    contact_page = ContactPage(page)

    # Mở trang Contact
    contact_page.open()

    # Nhấn Send khi form đang trống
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


@pytest.mark.ui
def test_contact_accepts_empty_attachment(page, tmp_path):
    """Goal: verify empty file attachment.
    Precondition: contact form is filled with valid information.
    Expected: empty attachment is accepted and form submission succeeds."""
    empty_file = tmp_path / "empty.txt"
    empty_file.write_bytes(b"")

    contact = ContactPage(page).open()

    contact.fill_form(
        first="QA",
        last="Tester",
        email="qa.tester@example.com",
        subject="Customer service",
        message="I am testing the empty file attachment feature."
    )

    contact.attach(empty_file)
    contact.submit()

    expect(contact.success).to_be_visible()


@pytest.mark.ui
def test_contact_rejects_non_empty_attachment(page, tmp_path):
    """Goal: verify non-empty file rejection.
    Precondition: contact form is filled with valid information.
    Expected: file containing data is rejected."""
    non_empty_file = tmp_path / "non_empty.txt"
    non_empty_file.write_text(
        "This file should be rejected.",
        encoding="utf-8"
    )

    contact = ContactPage(page).open()

    contact.fill_form(
        first="QA",
        last="Tester",
        email="qa.tester@example.com",
        subject=None,
        message="I am testing the non-empty file attachment feature."
    )

    contact.attach(non_empty_file)
    contact.submit()

    expect(contact.errors.first).to_be_visible()
