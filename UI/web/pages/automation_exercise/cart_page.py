from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.support.ui import WebDriverWait

from common.tools import GetLog
from config.automation_exercise import BASE_URL
from framework.base_page import BasePage

logger = GetLog.get_logger()


class CartPage(BasePage):
    """Automation Exercise shopping cart page."""

    cart_url = f"{BASE_URL}view_cart"
    cart_load_timeout = 20
    cart_load_attempts = 2
    cart_table = (By.ID, "cart_info_table")
    cart_rows = (By.CSS_SELECTOR, "#cart_info_table tbody tr")
    product_links = (By.CSS_SELECTOR, "#cart_info_table .cart_description h4 a")

    def open_page(self):
        for attempt in range(1, self.cart_load_attempts + 1):
            self.driver.get(self.cart_url)
            self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

            try:
                cart_wait = WebDriverWait(self.driver, self.cart_load_timeout)
                cart_wait.until(EC.presence_of_element_located(self.cart_table))
            except TimeoutException:
                if attempt < self.cart_load_attempts:
                    logger.warning(
                        "Cart table did not load on attempt %d; retrying: url=%s title=%s",
                        attempt,
                        self.driver.current_url,
                        self.driver.title,
                    )
                    continue

                logger.error(
                    "Cart page did not load: url=%s title=%s tables=%d rows=%d links=%d",
                    self.driver.current_url,
                    self.driver.title,
                    len(self.driver.find_elements(*self.cart_table)),
                    len(self.driver.find_elements(*self.cart_rows)),
                    len(self.driver.find_elements(*self.product_links)),
                )
                raise

            logger.info(
                "Cart page loaded: url=%s rows=%d links=%d",
                self.driver.current_url,
                len(self.driver.find_elements(*self.cart_rows)),
                len(self.driver.find_elements(*self.product_links)),
            )
            return

    def get_product_names(self):
        return [
            element.text.strip()
            for element in self.driver.find_elements(*self.product_links)
            if element.is_displayed() and element.text.strip()
        ]

    def wait_for_product(self, product_name):
        self.wait.until(lambda driver: product_name in self.get_product_names())

    def remove_product_by_name(self, product_name):
        rows = self.driver.find_elements(*self.cart_rows)
        for row in rows:
            if product_name in row.text:
                row.find_element(By.CSS_SELECTOR, "a.cart_quantity_delete").click()

                def product_removed(driver):
                    try:
                        return product_name not in self.get_product_names()
                    except StaleElementReferenceException:
                        return False

                self.wait.until(product_removed)
                return
        raise ValueError(f"购物车中找不到商品：{product_name}")
