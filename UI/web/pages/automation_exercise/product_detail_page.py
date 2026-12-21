from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from config.automation_exercise import BASE_URL
from framework.base_page import BasePage


class ProductDetailPage(BasePage):
    """Automation Exercise product detail page."""

    def __init__(self, driver, product_id):
        super().__init__(driver)
        self.product_id = str(product_id)
        self.product_url = f"{BASE_URL}product_details/{self.product_id}"

    product_name = (By.CSS_SELECTOR, ".product-information h2")
    add_to_cart_button = (By.CSS_SELECTOR, ".product-information button.cart")
    cart_confirmation = (
        By.XPATH,
        "//*[contains(normalize-space(), 'Your product has been added to cart')]",
    )

    def open_page(self):
        self.driver.get(self.product_url)
        self.wait.until(EC.visibility_of_element_located(self.product_name))
        self.wait.until(EC.element_to_be_clickable(self.add_to_cart_button))

    def get_product_name(self):
        return self.get_element_text(self.product_name)

    def add_to_cart(self):
        self.click(self.add_to_cart_button)
        self.wait.until(EC.visibility_of_element_located(self.cart_confirmation))
