from playwright.sync_api import Page
from pages.base_page import BasePage


class HomePage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.search_input = page.get_by_test_id("search-query")
        self.search_button = page.get_by_test_id("search-submit")
        self.sort_dropdown = page.get_by_test_id("sort")
        self.product_names = page.get_by_test_id("product-name")
        self.product_prices = page.get_by_test_id("product-price")

    def search_product(self, term: str):
        self.search_input.fill(term)
        self.search_button.click()

    def sort_by(self, option_value: str):
        self.sort_dropdown.select_option(option_value)

    def filter_by_category(self, category_name: str):
        self.page.get_by_label(category_name).check()

    def get_all_prices(self) -> list[float]:
        price_texts = self.product_prices.all_inner_texts()
        return [float(price.replace("$", "").strip()) for price in price_texts]