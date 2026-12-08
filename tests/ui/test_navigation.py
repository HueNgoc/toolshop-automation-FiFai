import re

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage


@pytest.mark.ui
def test_footer_github_link_opens_new_tab(page):
    """Goal: verify GitHub footer link opens a new tab."""
    home = HomePage(page).open()

    with page.context.expect_page() as page_info:
        home.open_github()

    github_page = page_info.value
    expect(github_page).to_have_url(
        re.compile(r"https://github\.com/")
    )
    github_page.close()
