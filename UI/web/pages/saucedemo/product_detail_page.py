from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from framework.base_page import BasePage


class ProductPage(BasePage):
    """商品详情页对象。"""

    product_name = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    product_description = (By.CSS_SELECTOR, '[data-test="inventory-item-desc"]')
    product_price = (By.CSS_SELECTOR, '[data-test="inventory-item-price"]')
    back_to_products_button = (By.ID, 'back-to-products')

    def wait_until_loaded(self):
        """等待商品详情页加载完成。"""
        self.wait.until(EC.url_contains("inventory-item.html"))
        self.wait.until(EC.visibility_of_element_located(self.product_name))

    def get_product_details(self):
        """读取当前商品的名称、描述和价格。"""
        return {
            "name": self.get_element_text(self.product_name),
            "description": self.get_element_text(self.product_description),
            "price": self.get_element_text(self.product_price),
        }

    def return_to_products(self):
        """从详情页返回商品列表。"""
        self.click(self.back_to_products_button)
