import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
pytestmark = pytest.mark.ui

# ---------------------------------------------------------------- B1.1 (together with the teacher)
@pytest.mark.smoke
@pytest.mark.ui
def test_search_keyword_shows_only_matching_products(page):
    """Goal: search filters the grid.
    Precondition: none.
    Expected: caption shows the keyword and every product name contains it."""
    home = HomePage(page).open().search("pliers")
    expect(home.search_completed).to_be_visible()
    expect(home.search_caption).to_contain_text("pliers")
    names = home.product_names.all_inner_texts()
    assert names, "search returned no products"
    assert all("pliers" in n.lower() for n in names), names



@pytest.mark.ui
def test_search_unknown_keyword_shows_no_results_message(page):
    """Goal: search for a keyword that does not exist.
    Precondition: none.
    Expected: no-results message is displayed and zero product cards."""
    home = HomePage(page).open().search("zzz-no-such-tool")

    expect(home.no_results).to_have_text(
        "There are no products found."
    )
    expect(home.product_names).to_have_count(0)

# ---------------------------------------------------------------- B1.7 (challenge)
@pytest.mark.parametrize("order", ["price,asc", "price,desc"])
def test_sort_by_price_orders_products(page, order):
    """Goal: sorting.
    Precondition: none.
    Expected: prices on the first page are sorted in the chosen direction."""
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    home.sort_by(order)
    expect(home.sorting_completed).to_be_visible()
    prices = home.prices()
    assert prices == sorted(prices, reverse=order.endswith("desc")), prices


@pytest.mark.regression
@pytest.mark.ui
def test_catalogue_next_page_shows_other_products(page, api):
    """Goal: the whole catalogue is browsable. Precondition: the API reports more than one page.
    Expected: the next-page control opens a page with other products.
    Trap on purpose: this test stays GREEN on BUGGY. BUGGY's pagination works; its button only lacks
    data-test, which the page object handles. Red on BUGGY counts only when the system is wrong."""
    meta = api.get("/products", params={"page": 1}).json()
    assert meta["total"] > meta["per_page"], "precondition: catalogue fits on one page"
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    first_page = home.product_names.all_inner_texts()
    home.go_to_next_page()
    expect(home.product_names.first).not_to_have_text(first_page[0])


@pytest.mark.smoke
def test_search_pliers(page):
    """
    Mục tiêu: Kiểm tra chức năng tìm kiếm sản phẩm pliers.
    Điều kiện: Người dùng mở trang chủ và nhập từ khóa pliers.
    Kết quả mong đợi: Tất cả tên sản phẩm hiển thị đều chứa pliers.
    """

    home_page = HomePage(page)

    # Mở trang chủ
    home_page.open()

    # Tìm kiếm sản phẩm
    home_page.search("pliers")

    # Chờ tìm kiếm hoàn tất
    expect(home_page.search_completed).to_be_visible()

    # Lấy danh sách tên sản phẩm
    product_names = home_page.product_names.all_inner_texts()

    # Kiểm tra có sản phẩm
    assert len(product_names) > 0, "Không tìm thấy sản phẩm!"

    # Kiểm tra tất cả sản phẩm đều chứa pliers
    for name in product_names:
        assert "pliers" in name.lower(), (
            f"Sản phẩm không chứa từ khóa pliers: {name}"
        )
