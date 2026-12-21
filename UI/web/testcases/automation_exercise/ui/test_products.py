from pages.automation_exercise.products_page import ProductsPage


class TestAutomationExerciseProducts:
    def test_ae_ui_002_product_list_has_product_data(self, driver):
        products_page = ProductsPage(driver)
        products_page.open_page()

        cards = products_page.get_product_cards()
        names = products_page.get_product_names()
        prices = products_page.get_product_prices()

        assert cards, "商品列表未显示商品卡片"
        assert names, "商品卡片中没有可见商品名称"
        assert prices, "商品卡片中没有可见商品价格"
        assert len(names) == len(prices), "商品名称和价格数量不一致"

    def test_ae_ui_003_search_returns_matching_product(self, driver):
        products_page = ProductsPage(driver)
        products_page.open_page()
        products_page.search("Blue Top")

        names = products_page.get_product_names()

        assert products_page.get_results_heading().upper() == "SEARCHED PRODUCTS"
        assert names, "搜索结果没有商品"
        assert any("blue top" in name.lower() for name in names)

    def test_ae_ui_002_product_cards_have_no_missing_name_or_price(self, driver):
        products_page = ProductsPage(driver)
        products_page.open_page()

        cards = products_page.get_product_cards()
        names = products_page.get_product_names()
        prices = products_page.get_product_prices()

        assert len(cards) == len(names), "存在缺少商品名称的商品卡片"
        assert len(cards) == len(prices), "存在缺少商品价格的商品卡片"

    def test_ae_ui_004_search_with_no_match_returns_no_products(self, driver):
        products_page = ProductsPage(driver)
        products_page.open_page()
        products_page.search("product-that-does-not-exist-20261221")

        names = products_page.get_product_names()

        assert products_page.get_results_heading().upper() == "SEARCHED PRODUCTS"
        assert not names, "无匹配关键词时不应显示商品卡片"
