
import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage


pytestmark = pytest.mark.ui


# ---------------------------------------------------------
# B1.1 - SEARCH PRODUCTS

@pytest.mark.smoke
def test_search_keyword_shows_only_matching_products(page):
    """
    Goal: search filters the product grid.
    Precondition: none.
    Expected: caption shows the keyword and every product name contains it.
    """
    home = HomePage(page).open().search("pliers")

    expect(home.search_completed).to_be_visible()
    expect(home.search_caption).to_contain_text("pliers")

    names = home.product_names.all_inner_texts()
    assert names, "Search returned no products"
    assert all("pliers" in name.lower() for name in names), names


# ---------------------------------------------------------
# SEARCH - UNKNOWN KEYWORD

def test_search_unknown_keyword_shows_no_results_message(page):
    """
    Goal: search for a keyword that does not exist.
    Precondition: none.
    Expected: no-results message is displayed and zero product cards.
    """
    home = HomePage(page).open().search("zzz-no-such-tool")

    expect(home.no_results).to_have_text(
        "There are no products found."
    )
    expect(home.product_names).to_have_count(0)


# ---------------------------------------------------------
# B1.8 - PAGINATION

@pytest.mark.regression
def test_catalogue_next_page_shows_other_products(page, api):
    """
    Goal: verify that the whole catalogue is browsable.
    Precondition: the API reports more than one page.
    Expected: the next page displays different products.
    """
    meta = api.get("/products", params={"page": 1}).json()
    assert meta["total"] > meta["per_page"], (
        "Precondition failed: catalogue fits on one page"
    )

    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()

    first_page = home.product_names.all_inner_texts()
    home.go_to_next_page()

    expect(home.product_names.first).not_to_have_text(first_page[0])
