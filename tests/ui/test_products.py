import os
import re

import pytest
from playwright.sync_api import expect

from pages.account_page import AccountPage
from pages.contact_page import ContactPage
from pages.home_page import HomePage
from pages.login_page import LoginPage


# ---------------------------------------------------------
# 1. DANH SÁCH VÀ TÌM KIẾM

@pytest.mark.ui
def test_search_unknown_keyword_shows_no_results_message(page):
    """
    Goal: search for a keyword that does not exist.
    Precondition: home page is accessible.
    Expected: no-results message is displayed and zero product cards.
    """
    home = HomePage(page).open().search("zzz-no-such-tool")

    expect(home.no_results).to_have_text(
        "There are no products found."
    )
    expect(home.product_names).to_have_count(0)


@pytest.mark.ui
@pytest.mark.parametrize("order", ["price,asc", "price,desc"])
def test_sort_by_price_orders_products(page, order):
    """
    Goal: sort products by price.
    Precondition: products are available.
    Expected: product prices are sorted in the selected direction.
    """
    home = HomePage(page).open()

    expect(home.product_names.first).to_be_visible()

    home.sort_by(order)

    expect(home.sorting_completed).to_be_visible()

    prices = home.prices()

    assert prices == sorted(
        prices,
        reverse=order.endswith("desc")
    ), prices


# ---------------------------------------------------------
# 2. BỘ LỌC

@pytest.mark.ui
def test_filter_by_hammer_category_shows_only_hammers(page):
    """
    Goal: filter products by Hammer category.
    Precondition: Hammer category is available.
    Expected: at least one product is displayed and every product name contains hammer.
    """
    home = HomePage(page).open()

    home.filter_by_category("Hammer")

    expect(home.filter_completed).to_be_visible()
    expect(home.product_names.first).to_be_visible()

    product_names = home.product_names.all_inner_texts()

    assert product_names, "No Hammer products were displayed"

    for name in product_names:
        assert "hammer" in name.lower(), name


# ---------------------------------------------------------
# 3. CHI TIẾT SẢN PHẨM

@pytest.mark.ui
def test_product_detail_shows_selected_product_name_and_price(page):
    """
    Goal: verify product details.
    Precondition: at least one product is available.
    Expected: detail page displays the selected product name and price.
    """
    home = HomePage(page).open()

    product_name = home.product_names.first.inner_text()
    product_price = home.prices()[0]

    product = home.open_product(product_name)

    expect(product.name).to_have_text(product_name)

    assert product.price() == pytest.approx(product_price)


# ---------------------------------------------------------
# 4. GIỎ HÀNG - B1.4

@pytest.mark.ui
def test_cart_line_price_equals_unit_price_times_quantity(page):
    """
    Goal: verify cart price calculations.
    Precondition: cart is empty and product is in stock.
    Expected: line price equals unit price times quantity and total is correct.
    """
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


# ---------------------------------------------------------
# 5. GIỎ HÀNG - B1.6

@pytest.mark.ui
def test_cart_continue_shopping_returns_to_home(page):
    """
    Goal: verify continue shopping navigation.
    Precondition: a product is available.
    Expected: clicking Continue Shopping returns to the product grid.
    """
    cart = (
        HomePage(page)
        .open()
        .open_product("Hammer")
        .add_to_cart()
        .go_to_cart()
    )

    expect(cart.product_titles.first).to_have_text("Hammer")

    home = cart.continue_shopping_to_home()

    expect(home.product_names.first).to_be_visible()


# ---------------------------------------------------------
# 6. XÁC THỰC - B1.5

@pytest.mark.ui
def test_login_empty_form_shows_required_errors(page):
    """
    Goal: verify required field validation.
    Precondition: login page is accessible.
    Expected: email and password required errors are displayed.
    """
    login = LoginPage(page).open()

    login.submit_button.click()

    expect(login.email_error).to_contain_text(
        "Email is required"
    )

    expect(login.password_error).to_contain_text(
        "Password is required"
    )


# ---------------------------------------------------------
# 7. TÀI KHOẢN - B2.12

@pytest.mark.ui
def test_logged_in_page_shows_user_menu(logged_in_page):
    """
    Goal: verify an authenticated user can access the account.
    Precondition: authentication state is saved in auth_state.
    Expected: account navigation displays QA Bot.
    """
    account = AccountPage(logged_in_page).open()

    expect(account.nav_menu).to_contain_text("QA Bot")


# ---------------------------------------------------------
# 8. PRICE SLIDER

@pytest.mark.ui
@pytest.mark.regression
def test_price_slider_filters_products(page):
    """
    Goal: verify maximum price slider.
    Precondition: product list is available.
    Expected: lowering the maximum price updates the product list.
    """
    home = HomePage(page).open()

    before = float(
        home.price_slider_max.get_attribute("aria-valuenow")
    )

    expected_names = home.lower_max_price(1)

    after = float(
        home.price_slider_max.get_attribute("aria-valuenow")
    )

    assert after < before
    assert expected_names, "API returned no products"

    expect(home.product_names).to_have_text(expected_names)

    prices = home.prices()

    assert prices, "No products displayed after filtering"
    assert all(price <= after for price in prices), prices

# ---------------------------------------------------------
# 9. CONTACT - FILE ATTACHMENT

@pytest.mark.ui
def test_contact_selects_empty_attachment(page, tmp_path):
    """
    Goal: verify that an empty file can be selected.
    Precondition: contact page is open.
    Expected: the empty file is attached to the input.
    """
    empty_file = tmp_path / "empty.txt"
    empty_file.write_bytes(b"")

    contact = ContactPage(page).open()
    contact.attach(empty_file)

    file_info = contact.attachment.evaluate(
        "(input) => ({count: input.files.length, "
        "name: input.files[0]?.name, size: input.files[0]?.size})"
    )

    assert file_info == {
        "count": 1,
        "name": "empty.txt",
        "size": 0
    }


@pytest.mark.ui
def test_contact_selects_non_empty_attachment(page, tmp_path):
    """
    Goal: verify that a non-empty file can be selected.
    Precondition: contact page is open.
    Expected: the selected file has the expected name and size.
    """
    non_empty_file = tmp_path / "non_empty.txt"
    non_empty_file.write_text(
        "Testing file attachment.",
        encoding="utf-8"
    )

    contact = ContactPage(page).open()
    contact.attach(non_empty_file)

    file_info = contact.attachment.evaluate(
        "(input) => ({count: input.files.length, "
        "name: input.files[0]?.name, size: input.files[0]?.size})"
    )

    assert file_info["count"] == 1
    assert file_info["name"] == "non_empty.txt"
    assert file_info["size"] > 0

# ---------------------------------------------------------
# 10. GITHUB - NEW TAB

@pytest.mark.ui
@pytest.mark.regression
def test_footer_github_link_opens_new_tab(page):
    """
    Goal: verify GitHub footer link opens a new tab.
    Precondition: home page is displayed.
    Expected: GitHub opens in a new browser tab.
    """
    home = HomePage(page).open()

    github_page = home.open_github_in_new_tab()

    expect(github_page).to_have_url(
        re.compile(r"https://github\.com/")
    )

    github_page.close()
