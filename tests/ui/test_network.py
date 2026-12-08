import json
import re

import pytest  # noqa: F401
from playwright.sync_api import expect

from pages.account_page import AccountPage
from pages.home_page import HomePage  # noqa: F401
pytestmark = pytest.mark.ui
PRODUCT_LIST = re.compile(r"/products(\?.*)?$")
EMPTY_PAGE = {"current_page": 1, "data": [], "from": None, "last_page": 1,
              "per_page": 9, "to": None, "total": 0}


# ---------------------------------------------------------------- B2.7
@pytest.mark.ui
@pytest.mark.smoke
def test_home_without_images_still_lists_products(page):
    """Goal: the page works without images. Precondition: none.
    Expected: product names visible AND at least one image request was aborted (prove the route ran)."""
    blocked = []

    def block(route):
        blocked.append(route.request.url)
        route.abort()

    page.route(re.compile(r"\.(png|jpe?g|webp|avif|svg)(\?.*)?$"), block)
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    assert blocked, "no image request was blocked"


# ---------------------------------------------------------------- B2.8
@pytest.mark.ui
def test_home_with_empty_product_list_shows_no_results(page):
    """Goal: empty state of the grid. Precondition: list API mocked with EMPTY_PAGE.
    Expected: 'There are no products found.' and 0 product cards."""
    page.route(PRODUCT_LIST, lambda route: route.fulfill(
        status=200, content_type="application/json", body=json.dumps(EMPTY_PAGE)))
    home = HomePage(page).open()
    expect(home.no_results).to_have_text("There are no products found.")
    expect(home.product_names).to_have_count(0)


# ---------------------------------------------------------------- B2.9
def test_home_when_product_api_fails_page_stays_usable(page):
    """Goal: resilience. Precondition: list API returns 500.
    Expected: 0 product cards and the search box is still editable."""
    page.route(PRODUCT_LIST, lambda route: route.fulfill(status=500, body="{}"))
    home = HomePage(page).open()
    expect(home.search_box).to_be_editable()
    expect(home.product_names).to_have_count(0)