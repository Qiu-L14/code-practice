from selenium.webdriver.common.by import By

from pages.automation_exercise.home_page import HomePage


class TestAutomationExerciseHome:
    def test_ae_ui_001_home_and_navigation_are_available(self, driver):
        home_page = HomePage(driver)
        home_page.open_page()

        navigation = " ".join(home_page.get_navigation_labels())

        assert driver.title == "Automation Exercise"
        assert "Home" in navigation
        assert "Products" in navigation
        assert "Cart" in navigation
        assert "Signup / Login" in navigation

    def test_ae_ui_001_home_does_not_show_error_page(self, driver):
        """打开首页后，不应展示常见的错误页面状态。"""
        home_page = HomePage(driver)
        home_page.open_page()

        body_text = driver.find_element(By.TAG_NAME, "body").text.lower()

        assert "page not found" not in body_text
        assert "internal server error" not in body_text
