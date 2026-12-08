import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage


# B1.4
@pytest.mark.ui
def test_cart_line_price_equals_unit_price_times_quantity(page):
    """Goal: verify cart price calculations.
    Precondition: cart is empty and product is in stock.
    Expected: line price equals unit price times quantity and total is correct."""
    product = HomePage(page).open().open_product("Hammer")

    unit = product.price()

    product.add_to_cart(quantity=2)

    expect(product.cart_quantity).to_have_text("2")

    cart = product.go_to_cart()

    expect(cart.product_titles).to_have_count(1)

    assert cart.line_totals() == [
        pytest.approx(unit * 2)
    ]

    assert cart.total_value() == pytest.approx(
        sum(cart.line_totals())
    )


# B1.6
@pytest.mark.ui
def test_cart_continue_shopping_returns_to_home(page):
    """Goal: verify continue shopping navigation.
    Precondition: none.
    Expected: clicking Continue Shopping returns to the product grid."""
    cart = (
        HomePage(page)
        .open()
        .open_product("Hammer")
        .add_to_cart()
        .go_to_cart()
    )

    expect(cart.product_titles.first).to_have_text("Hammer")

    cart.continue_shopping.click()

    expect(
        HomePage(page).product_names.first
    ).to_be_visible()


@pytest.mark.smoke
def test_add_product_to_cart(page):
    """
    Mục tiêu: Kiểm tra chức năng thêm sản phẩm vào giỏ hàng.
    Điều kiện: Người dùng mở sản phẩm Claw Hammer.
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
