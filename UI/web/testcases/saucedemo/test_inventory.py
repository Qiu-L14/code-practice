import pytest

from pages.saucedemo.inventory_page import InventoryPage
from pages.saucedemo.login_page import LoginPage
from pages.saucedemo.product_detail_page import ProductPage


@pytest.fixture
def logged_in_inventory(driver):
    """登录 SauceDemo 并等待商品列表加载，浏览器由 driver fixture 负责关闭。"""
    login_page = LoginPage(driver)
    login_page.open_page()
    login_page.login("standard_user", "secret_sauce")

    inventory_page = InventoryPage(driver)
    inventory_page.wait_until_loaded()
    return inventory_page


class TestInventory:
    def test_inventory_list_displays_all_products(self, logged_in_inventory):
        """验证商品列表包含预期商品及完整的展示信息。"""
        products = logged_in_inventory.get_products()

        assert len(products) == 6, f"预期显示 6 件商品，实际显示 {len(products)} 件"
        assert all(product["name"] for product in products), "存在没有名称的商品"
        assert all(product["description"] for product in products), "存在没有描述的商品"
        assert all(product["price"].startswith("$") for product in products), "存在格式异常的商品价格"

    def test_product_detail_matches_selected_inventory_item(self, logged_in_inventory):
        """验证从列表打开的商品详情与列表数据一致。"""
        expected_product = logged_in_inventory.get_products()[0]

        logged_in_inventory.open_product(expected_product["name"])
        product_page = ProductPage(logged_in_inventory.driver)
        product_page.wait_until_loaded()
        actual_product = product_page.get_product_details()

        assert actual_product == expected_product

    def test_return_from_product_detail_to_inventory(self, logged_in_inventory):
        """验证从商品详情返回后，商品列表仍能正常显示。"""
        expected_product = logged_in_inventory.get_products()[0]

        logged_in_inventory.open_product(expected_product["name"])
        product_page = ProductPage(logged_in_inventory.driver)
        product_page.wait_until_loaded()
        product_page.return_to_products()

        logged_in_inventory.wait_until_loaded()
        assert len(logged_in_inventory.get_products()) == 6
