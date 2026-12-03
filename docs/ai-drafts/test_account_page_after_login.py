"""AI-generated draft for review; this file is not part of the test suite."""

import pytest
from playwright.sync_api import expect

from pages.account_page import AccountPage


@pytest.mark.ui
@pytest.mark.smoke
def test_account_page_after_login(logged_in_page):
    account = AccountPage(logged_in_page).open()

    expect(account.title).to_be_visible()
