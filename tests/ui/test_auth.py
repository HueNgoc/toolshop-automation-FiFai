import re

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
pytestmark = pytest.mark.ui


# ---------------------------------------------------------------- B1.5
def test_login_unknown_email_shows_invalid_credentials(page):
    """Goal: invalid credentials are rejected.
    Precondition: an e-mail with no account. NEVER a shared account: Toolshop counts failed
    logins (failed_login_attempts) and can lock it for the whole class.
    Expected: 'Invalid email or password' and the URL still ends with /auth/login."""
    login = LoginPage(page).open().login("nobody-here@example.com", "Wrong-Password-123")
    expect(login.error).to_contain_text("Invalid email or password")
    expect(page).to_have_url(re.compile(r"/auth/login$"))


def test_login_empty_form_shows_required_errors(page):
    """Goal: client-side validation.
    Precondition: none.
    Expected: 'Email is required' and 'Password is required'."""
    login = LoginPage(page).open()
    login.submit_button.click()
    expect(login.email_error).to_contain_text("Email is required")
    expect(login.password_error).to_contain_text("Password is required")
