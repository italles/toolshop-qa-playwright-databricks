from playwright.sync_api import Page, expect
from pages.home_page import HomePage


def test_search_product_returns_matching_results(page: Page):
    home = HomePage(page)
    home.navigate()

    home.search_product("Pliers")

    expect(home.product_names.first).to_be_visible()
    names = home.product_names.all_inner_texts()
    assert len(names) > 0
    assert all("pliers" in name.lower() for name in names)


def test_sort_products_by_price_low_to_high(page: Page):
    home = HomePage(page)
    home.navigate()

    home.sort_by("price,asc")
    page.wait_for_load_state("networkidle")

    prices = home.get_all_prices()
    assert len(prices) > 0
    assert prices == sorted(prices)


def test_filter_products_by_category(page: Page):
    home = HomePage(page)
    home.navigate()

    home.filter_by_category("Hand Tools")
    page.wait_for_load_state("networkidle")

    expect(home.product_names.first).to_be_visible()
    assert home.product_names.count() > 0