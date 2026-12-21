from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from config.automation_exercise import BASE_URL
from framework.base_page import BasePage


class ProductsPage(BasePage):
    """Automation Exercise product listing and search page."""

    products_url = f"{BASE_URL}products"
    search_input = (By.ID, "search_product")
    search_button = (By.ID, "submit_search")
    product_cards = (By.CSS_SELECTOR, ".features_items .product-image-wrapper")
    product_names = (By.CSS_SELECTOR, ".features_items .productinfo p")
    product_prices = (By.CSS_SELECTOR, ".features_items .productinfo h2")
    results_heading = (By.CSS_SELECTOR, ".features_items h2.title")
    category_panel = (By.CSS_SELECTOR, ".category-products")
    brands_panel = (By.CSS_SELECTOR, ".brands_products")

    def open_page(self):
        self.driver.get(self.products_url)
        self.wait_until_loaded()

    def wait_until_loaded(self):
        self.wait.until(EC.visibility_of_element_located(self.search_input))
        self.wait.until(EC.visibility_of_element_located(self.category_panel))
        self.wait.until(EC.visibility_of_element_located(self.brands_panel))
        self.wait.until(lambda driver: driver.find_elements(*self.product_cards))

    def get_product_cards(self):
        return self.driver.find_elements(*self.product_cards)

    def get_product_names(self):
        return [
            element.text.strip()
            for element in self.driver.find_elements(*self.product_names)
            if element.is_displayed() and element.text.strip()
        ]

    def get_product_prices(self):
        return [
            element.text.strip()
            for element in self.driver.find_elements(*self.product_prices)
            if element.is_displayed() and element.text.strip()
        ]

    def search(self, keyword):
        self.input_text(self.search_input, keyword)
        self.click(self.search_button)
        self.wait.until(EC.url_contains("search="))
        self.wait.until(
            lambda driver: self.get_results_heading().upper() == "SEARCHED PRODUCTS"
        )

    def get_results_heading(self):
        return self.get_element_text(self.results_heading)
