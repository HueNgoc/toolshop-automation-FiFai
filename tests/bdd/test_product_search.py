
import pytest
from pytest_bdd import given, parsers, scenario, then, when
from playwright.sync_api import expect

from pages.home_page import HomePage


pytestmark = [pytest.mark.bdd, pytest.mark.ui]

@scenario("product_search.feature", "Search for existing products")
def test_search_for_existing_products():
    """Goal: verify that product search returns matches for each example keyword.
    Precondition: the customer can open a catalog with products matching the keyword.
    Expected: results are displayed and every product name contains the expected keyword.
    """


@scenario("product_search.feature", "Search for a product that does not exist")
def test_search_for_a_product_that_does_not_exist():
    """Goal: verify the empty state for a search with no matches.
    Precondition: the customer can open a catalog with no product matching the test keyword.
    Expected: 'There are no products found.' is shown and the product grid is empty.
    """


@pytest.fixture
def home(page):
    """Open the product catalog and return its Page Object."""
    return HomePage(page).open()


@given("the customer is viewing the product catalog")
def customer_views_product_catalog(home):
    return home


@when(parsers.parse('the customer searches for "{keyword}"'))
def customer_searches_for_keyword(home, keyword):
    home.search(keyword)
    expect(home.search_completed).to_be_visible()


@then(parsers.parse(
    'the search results include products matching "{expected_keyword}"'
))
def search_results_include_keyword(home, expected_keyword):
    expect(home.product_names.first).to_be_visible()

    product_names = home.product_names.all_text_contents()

    assert len(product_names) > 0, "No products were displayed"

    for name in product_names:
        assert expected_keyword.lower() in name.lower(), (
            f"Product '{name}' does not contain '{expected_keyword}'"
        )


@then("the customer sees a message that no products were found")
def customer_sees_no_products_message(home):
    expect(home.no_results).to_have_text(
        "There are no products found."
    )
    expect(home.product_names).to_have_count(0)
