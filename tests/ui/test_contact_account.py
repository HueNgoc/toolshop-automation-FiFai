"""Buoi 4 - B4.6: the AI-written contact test after review (reference answer)."""
import pytest
from playwright.sync_api import expect

from pages.account_page import AccountPage
from pages.contact_page import ContactPage
pytestmark = pytest.mark.ui
MESSAGE = "Automated test message from our group, long enough to pass the validation rule."


@pytest.mark.ui
def test_contact_without_subject_shows_subject_required(page):
    """Goal: the contact form requires a subject.
    Precondition: guest user (not logged in).
    Expected: the error 'Subject is required' under the subject field."""
    contact = ContactPage(page).open()
    contact.first_name.fill("QA")
    contact.last_name.fill("Bot")
    contact.email.fill("qa@example.com")
    contact.message.fill("Automated test message that is long enough to pass validation.")
    contact.submit()
    expect(contact.errors).to_contain_text(["Subject is required"])


@pytest.mark.ui
def test_contact_attachment_with_content_is_rejected(page, tmp_path):
    """Goal: verify that the contact form rejects a non-empty attachment.
    Precondition: a non-empty .txt file and valid values for the other form fields.
    Expected: the form reports 'File should be empty.'."""
    note = tmp_path / "note.txt"
    note.write_text("not empty")
    contact = ContactPage(page).open().fill_form(
        "QA", "Bot", "qa@example.com", "webmaster",
        "Automated test message that is long enough to pass validation.")
    contact.attach(note).submit()
    expect(contact.errors).to_contain_text(["File should be empty."])

# ---------------------------------------------------------------- B2.12 (given): storage state, login once per session
@pytest.mark.regression
def test_account_logged_in_user_sees_own_name(logged_in_page):
    """Goal: reuse a saved login (storage_state, fixture auth_state in conftest.py).
    Precondition: the group's own account, logged in once per session.
    Expected: the account page opens with title "My account" and the menu shows "QA Bot"."""
    account = AccountPage(logged_in_page).open()
    expect(account.title).to_have_text("My account")
    expect(account.nav_menu).to_contain_text("QA Bot")

@pytest.mark.smoke
def test_contact_empty_form_shows_required_errors(page):
    """
    Mục tiêu: Kiểm tra validation khi gửi form Contact trống.
    Tiền điều kiện: Người dùng mở trang Contact với form trống.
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
