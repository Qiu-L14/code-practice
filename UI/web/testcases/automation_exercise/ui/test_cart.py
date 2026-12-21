from pages.automation_exercise.cart_page import CartPage
from pages.automation_exercise.product_detail_page import ProductDetailPage


class TestAutomationExerciseCart:
    def test_ae_ui_007_add_product_to_cart(self, driver):
        product_name = "Blue Top"
        detail_page = ProductDetailPage(driver, product_id=1)
        cart_page = CartPage(driver)

        try:
            detail_page.open_page()
            assert detail_page.get_product_name() == product_name

            detail_page.add_to_cart()
            cart_page.open_page()
            cart_page.wait_for_product(product_name)

            assert product_name in cart_page.get_product_names()
        finally:
            cart_page.open_page()
            if product_name in cart_page.get_product_names():
                cart_page.remove_product_by_name(product_name)

    def test_ae_ui_008_removed_product_is_not_in_cart(self, driver):
        product_name = "Blue Top"
        detail_page = ProductDetailPage(driver, product_id=1)
        cart_page = CartPage(driver)
        removed = False

        try:
            detail_page.open_page()
            assert detail_page.get_product_name() == product_name

            detail_page.add_to_cart()
            cart_page.open_page()
            cart_page.wait_for_product(product_name)
            assert product_name in cart_page.get_product_names()

            cart_page.remove_product_by_name(product_name)
            removed = True

            assert product_name not in cart_page.get_product_names()
        finally:
            if not removed:
                cart_page.open_page()
                if product_name in cart_page.get_product_names():
                    cart_page.remove_product_by_name(product_name)
