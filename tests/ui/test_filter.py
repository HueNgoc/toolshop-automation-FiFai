import os

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage


@pytest.mark.ui
def test_filter_by_hammer_category_shows_only_hammers(page):
    """Goal: filter products by Hammer category.
    Precondition: Hammer category is available.
    Expected: every displayed product name contains hammer."""
    home = HomePage(page).open()

    home.filter_by_category("Hammer")

    expect(home.product_names).to_have_count(7)

    for name in home.product_names.all_text_contents():
        assert "hammer" in name.lower(), name


@pytest.mark.ui
def test_price_slider_filters_products(page):
    """Goal: verify maximum price slider.
    Precondition: product list is available.
    Expected: maximum price decreases by one and API receives the new price limit."""

    home = HomePage(page).open()

    # Get initial maximum price
    before = float(
        home.price_slider_max.get_attribute("aria-valuenow")
    )

    api_requests = []

    def record_request(request):
        api_url = os.getenv(
            "API_URL",
            "https://api.practicesoftwaretesting.com"
        ).rstrip("/")

        if request.url.startswith(f"{api_url}/products"):
            api_requests.append(request)

     # Start listening for API requests
    page.on("request", record_request)

    # Decrease maximum price by one
    home.decrease_max_price()

    after = float(
        home.price_slider_max.get_attribute("aria-valuenow")
    )

    # Verify slider value
    assert after == before - 1

    # Verify API request
    expect(home.product_names.first).to_be_visible()

    assert api_requests, "API products was not called"

    request = api_requests[-1]

    assert request.method == "QUERY"

    payload = request.post_data_json

    assert payload["between"] == f"price,1,{int(after)}"

    # Verify displayed product prices
    prices = home.prices()

    assert prices, "No products displayed after filtering"

    assert all(price <= after for price in prices), prices
