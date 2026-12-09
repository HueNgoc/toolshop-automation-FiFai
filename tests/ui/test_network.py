
import json
import os
import re

import pytest
from playwright.sync_api import expect

from pages.account_page import AccountPage
from pages.home_page import HomePage


pytestmark = pytest.mark.ui

PRODUCT_LIST = re.compile(r"/products(\?.*)?$")

EMPTY_PAGE = {
    "current_page": 1,
    "data": [],
    "from": None,
    "last_page": 1,
    "per_page": 9,
    "to": None,
    "total": 0,
}


# ---------------------------------------------------------
# 1. NETWORK - BLOCK IMAGE REQUESTS (B2.7)

@pytest.mark.smoke
def test_home_without_images_still_lists_products(page):
    """
    Goal: verify the home page works when image requests fail.
    Precondition: the product list API is available.
    Expected: product names remain visible when image requests are blocked.
    """
    blocked_images = []

    def block_image_request(route):
        blocked_images.append(route.request.url)
        route.abort()

    page.route(
        re.compile(r"\.(png|jpe?g|webp|avif|svg)(\?.*)?$"),
        block_image_request
    )

    home = HomePage(page).open()

    expect(home.product_names.first).to_be_visible()
    assert blocked_images, "No image request was blocked"


# ---------------------------------------------------------
# 2. NETWORK - MOCK EMPTY PRODUCT LIST (B2.8)

def test_home_with_empty_product_list_shows_no_results(page):
    """
    Goal: verify the empty state of the product grid.
    Precondition: product list API is mocked with an empty response.
    Expected: no-results message is displayed and zero product cards exist.
    """
    page.route(
        PRODUCT_LIST,
        lambda route: route.fulfill(
            status=200,
            content_type="application/json",
            body=json.dumps(EMPTY_PAGE)
        )
    )

    home = HomePage(page).open()

    expect(home.no_results).to_have_text(
        "There are no products found."
    )
    expect(home.product_names).to_have_count(0)


# ---------------------------------------------------------
# 3. ACCOUNT - AUTHENTICATED USER (B2.12)

@pytest.mark.smoke
def test_account_page_after_login(logged_in_page):
    """
    Goal: verify an authenticated user can access the account page.
    Precondition: authentication state is available.
    Expected: account URL is displayed and page title is My account.
    """
    account = AccountPage(logged_in_page).open()

    expect(logged_in_page).to_have_url(
        re.compile(r"/account$")
    )
    expect(account.title).to_have_text("My account")


# ---------------------------------------------------------
# 4. NETWORK - MOCK CUSTOM PRODUCT LIST

def test_home_displays_custom_mocked_product(page):
    """
    Goal: verify the product grid displays data returned by a mocked API.
    Precondition: TEST_EXTERNAL_URL is configured and the product list API is mocked.
    Expected: only the mocked product name and price are displayed.
    """
    mocked_product = {
        "id": "MOCKPRODUCT000000000000001",
        "name": "Mock Test Product",
        "description": "Product used for route testing",
        "price": 12.5,
        "is_location_offer": False,
        "is_rental": False,
        "co2_rating": "D",
        "in_stock": True,
        "is_eco_friendly": False,
        "product_image": {
            "id": "MOCKIMAGE00000000000000001",
            "by_name": "Test",
            "by_url": os.environ["TEST_EXTERNAL_URL"],
            "source_name": "Test",
            "source_url": os.environ["TEST_EXTERNAL_URL"],
            "file_name": "mock.avif",
            "title": "Mock product image"
        },
        "category": {
            "id": "MOCKCATEGORY00000000000001",
            "name": "Mock Category",
            "slug": "mock-category"
        },
        "brand": {
            "id": "MOCKBRAND000000000000001",
            "name": "Mock Brand"
        }
    }

    mocked_response = {
        "current_page": 1,
        "data": [mocked_product],
        "from": 1,
        "last_page": 1,
        "per_page": 9,
        "to": 1,
        "total": 1
    }

    page.route(
        PRODUCT_LIST,
        lambda route: route.fulfill(
            status=200,
            content_type="application/json",
            body=json.dumps(mocked_response)
        )
    )

    home = HomePage(page).open()

    expect(home.product_names).to_have_text(["Mock Test Product"])

    prices = home.prices()
    assert prices == [12.5], prices


# ---------------------------------------------------------
# 5. NETWORK - PRODUCT API FAILURE (B2.9)

def test_home_when_product_api_fails_page_stays_usable(page):
    """
    Goal: verify the home page remains usable when the product API fails.
    Precondition: product list API returns HTTP 500.
    Expected: search box remains editable and no product cards are displayed.
    """
    page.route(
        PRODUCT_LIST,
        lambda route: route.fulfill(
            status=500,
            content_type="application/json",
            body="{}"
        )
    )

    home = HomePage(page).open()

    expect(home.search_box).to_be_editable()
    expect(home.product_names).to_have_count(0)
