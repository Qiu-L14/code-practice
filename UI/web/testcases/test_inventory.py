from framework.driver_factory import DriverFactory
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from pages.product_detail_page import ProductPage


class TestInventory:
    def setup_method(self):
        self.driver = DriverFactory.create_driver()
        self.login_page = LoginPage(self.driver)
        self.inventory_page = InventoryPage(self.driver)
        self.login_page.open_page()
        self.login_page.login("standard_user", "secret_sauce")
        self.inventory_page.wait_until_loaded()

    def teardown_method(self):
        self.driver.quit()

    def test_inventory_list_displays_all_products(self):
        products = self.inventory_page.get_products()

        assert len(products) == 6, f"预期显示 6 件商品，实际显示 {len(products)} 件"
        assert all(product["name"] for product in products), "存在没有名称的商品"
        assert all(product["description"] for product in products), "存在没有描述的商品"
        assert all(product["price"].startswith("$") for product in products), "存在格式异常的商品价格"

    def test_product_detail_matches_selected_inventory_item(self):
        expected_product = self.inventory_page.get_products()[0]

        self.inventory_page.open_product(expected_product["name"])
        product_page = ProductPage(self.driver)
        product_page.wait_until_loaded()
        actual_product = product_page.get_product_details()

        assert actual_product == expected_product

    def test_return_from_product_detail_to_inventory(self):
        expected_product = self.inventory_page.get_products()[0]

        self.inventory_page.open_product(expected_product["name"])
        product_page = ProductPage(self.driver)
        product_page.wait_until_loaded()
        product_page.return_to_products()

        self.inventory_page.wait_until_loaded()
        assert len(self.inventory_page.get_products()) == 6