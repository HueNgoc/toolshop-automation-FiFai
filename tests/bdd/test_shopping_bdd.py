import pytest
from pytest_bdd import given, parsers, scenario, then, when
from playwright.sync_api import expect

from pages.home_page import HomePage

pytestmark = [
    pytest.mark.bdd,
    pytest.mark.ui,
    pytest.mark.regression,
]

@scenario("shopping.feature", "Add a product and verify cart calculations")
def test_add_a_product_and_verify_cart_calculations():
    """Goal: verify cart quantities and prices for each shopping example.
    Precondition: the catalog contains the selected product and the cart starts empty.
    Expected: the badge and the single cart item show the selected quantity. The line
    price matches unit price times quantity and the cart total matches the sum of lines.
    """


@pytest.fixture
def shopping_context(page):
    return {
        "home": HomePage(page).open(),
        "unit_price": None,
        "quantity": None,
        "product_name": None,
        "cart": None,
    }


@given("I am on the home page")
def customer_is_on_home_page(shopping_context):
    return shopping_context


@when(parsers.parse('I search for "{keyword}"'))
def customer_searches_product(shopping_context, keyword):
    home = shopping_context["home"]
    home.search(keyword)
    expect(home.search_completed).to_be_visible()


@when(parsers.parse('I open the product "{product}"'))
def customer_opens_product(shopping_context, product):
    product_page = shopping_context["home"].open_product(product)
    expect(product_page.name).to_have_text(product)

    shopping_context["product_name"] = product
    shopping_context["unit_price"] = product_page.price()
    shopping_context["product_page"] = product_page


@when(parsers.parse("I add it to the cart with quantity {quantity:d}"))
def customer_adds_product_to_cart(shopping_context, quantity):
    product_page = shopping_context["product_page"]
    product_page.add_to_cart(quantity)

    expect(product_page.cart_quantity).to_have_text(str(quantity))
    shopping_context["quantity"] = quantity


@when("I open the cart")
def customer_opens_cart(shopping_context):
    shopping_context["cart"] = (
        shopping_context["product_page"].go_to_cart()
    )


@then(parsers.parse(
    'the cart contains "{product}" with quantity {quantity:d}'
))
def cart_contains_product_and_quantity(shopping_context, product, quantity):
    cart = shopping_context["cart"]

    expect(cart.product_titles).to_have_count(1)
    expect(cart.product_titles.first).to_have_text(product)
    expect(cart.quantities.first).to_have_value(str(quantity))


@then(parsers.parse(
    "the line price equals the unit price times {quantity:d}"
))
def line_price_matches_unit_price(shopping_context, quantity):
    cart = shopping_context["cart"]
    unit_price = shopping_context["unit_price"]

    assert cart.line_totals() == pytest.approx([unit_price * quantity])


@then("the cart total equals the sum of the line prices")
def cart_total_equals_sum_of_lines(shopping_context):
    cart = shopping_context["cart"]

    assert cart.total_value() == pytest.approx(sum(cart.line_totals()))
