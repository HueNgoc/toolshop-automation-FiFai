import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
pytestmark = pytest.mark.ui

# ---------------------------------------------------------------- B1.4
def test_cart_line_price_equals_unit_price_times_quantity(page):
    """Goal: cart arithmetic.
    Precondition: empty cart (a new context per test gives you one).
    Expected: line price = unit price x 2 and total = sum of the lines."""
    product = HomePage(page).open().open_product("Combination Pliers")
    unit = product.price()
    product.add_to_cart(quantity=2)
    expect(product.cart_quantity).to_have_text("2")
    cart = product.go_to_cart()
    expect(cart.product_titles).to_have_count(1)
    assert cart.line_totals() == [pytest.approx(unit * 2)]
    assert cart.total_value() == pytest.approx(sum(cart.line_totals()))


# B1.6
def test_cart_continue_shopping_returns_to_product_list(page):
    """Goal: the shopper can go back to the shop from the cart.
    Precondition: one product in the cart.
    Expected: after "Continue Shopping" the product grid is visible again."""
    product = HomePage(page).open().open_product("Hammer").add_to_cart()
    expect(product.cart_quantity).to_have_text("1")  # wait until the cart has the item, then open it
    cart = product.go_to_cart()
    expect(cart.product_titles.first).to_have_text("Hammer")
    cart.continue_shopping.click()
    expect(HomePage(page).product_names.first).to_be_visible()


@pytest.mark.smoke
def test_add_product_to_cart(page):
    """
    Mục tiêu: Kiểm tra chức năng thêm sản phẩm vào giỏ hàng.
    Tiền điều kiện: Claw Hammer có trong catalog và giỏ hàng ban đầu trống.
    Kết quả mong đợi: Badge giỏ hàng hiển thị số lượng 3.
    """

    home_page = HomePage(page)

    # Mở trang chủ
    home_page.open()

    # Tìm kiếm sản phẩm Claw Hammer
    home_page.search("Claw Hammer")

    # Mở chính xác sản phẩm Claw Hammer
    product_page = home_page.open_product("Claw Hammer")

    # Thêm sản phẩm với số lượng 3
    product_page.add_to_cart(3)

    # Kiểm tra badge giỏ hàng hiển thị 3
    expect(product_page.cart_quantity).to_have_text("3")
