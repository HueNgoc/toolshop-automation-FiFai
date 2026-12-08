import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage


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
