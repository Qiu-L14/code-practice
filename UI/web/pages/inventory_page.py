from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from framework.base_page import BasePage


class InventoryPage(BasePage):
    """商品列表页对象。页面操作和数据读取放在这里，测试断言放在 testcases 中。"""

    inventory_container = (By.ID, 'inventory_container')
    inventory_items = (By.CSS_SELECTOR, '[data-test="inventory-item"]')
    product_name = (By.CSS_SELECTOR, '[data-test="inventory-item-name"]')
    product_description = (By.CSS_SELECTOR, '[data-test="inventory-item-desc"]')
    product_price = (By.CSS_SELECTOR, '[data-test="inventory-item-price"]')

    def wait_until_loaded(self):
        """等待商品列表页加载完成。"""
        self.wait.until(EC.url_contains("/inventory.html"))
        self.wait.until(EC.visibility_of_element_located(self.inventory_container))

    def get_products(self):
        """读取列表中的商品信息，返回名称、描述和价格。"""
        self.wait.until(EC.visibility_of_element_located(self.inventory_container))
        items = self.driver.find_elements(*self.inventory_items)

        return [
            {
                "name": item.find_element(*self.product_name).text.strip(),
                "description": item.find_element(*self.product_description).text.strip(),
                "price": item.find_element(*self.product_price).text.strip(),
            }
            for item in items
        ]

    def open_product(self, product_name):
        """根据商品名称打开对应的商品详情页。"""
        self.wait.until(EC.visibility_of_element_located(self.inventory_container))
        items = self.driver.find_elements(*self.inventory_items)

        for item in items:
            name = item.find_element(*self.product_name).text.strip()
            if name == product_name:
                item.find_element(*self.product_name).click()
                return

        raise ValueError(f"商品列表中找不到：{product_name}")
