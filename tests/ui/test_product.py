import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
pytestmark = pytest.mark.ui

@pytest.mark.ui
@pytest.mark.parametrize("order", ["price,asc", "price,desc"])
def test_sort_by_price_orders_products(page, order):
    """Goal: sort products by price.
    Precondition: products are available.
    Expected: product prices are sorted in the selected direction."""
    home = HomePage(page).open()

    expect(home.product_names.first).to_be_visible()
    home.sort_by(order)
    expect(home.sorting_completed).to_be_visible()

    prices = home.prices()

    assert prices == sorted(
        prices,
        reverse=order.endswith("desc")
    ), prices


@pytest.mark.ui
def test_product_detail_shows_selected_product_name_and_price(page):
    """Goal: verify product details.
    Precondition: at least one product is available.
    Expected: detail page displays the selected product name and price."""
    home = HomePage(page).open()

    product_name = home.product_names.first.inner_text()
    product_price = home.prices()[0]

    product = home.open_product(product_name)

    expect(product.name).to_have_text(product_name)
    assert product.price() == pytest.approx(product_price)

# ---------------------------------------------------------------- B1.3
def test_product_add_quantity_three_updates_cart_badge(page):
    """Goal: add-to-cart uses the chosen quantity.
    Precondition: product 'Claw Hammer' exists.
    Expected: toast 'Product added to shopping cart' and the cart badge shows 3."""
    product = HomePage(page).open().open_product("Claw Hammer")
    expect(product.name).to_have_text("Claw Hammer")
    product.add_to_cart(quantity=3)
    expect(product.toast).to_contain_text("Product added to shopping cart")
    expect(product.cart_quantity).to_have_text("3")

@pytest.mark.regression
@pytest.mark.ui
def test_product_add_to_cart_shows_success_message(page):
    """Goal: verify the confirmation shown after adding a product to the cart.
    Precondition: Combination Pliers is available in the catalog.
    Expected: the first toast reads 'Product added to shopping cart.'."""
    product = HomePage(page).open().open_product("Combination Pliers").add_to_cart()
    expect(product.toast.first).to_have_text("Product added to shopping cart.")
