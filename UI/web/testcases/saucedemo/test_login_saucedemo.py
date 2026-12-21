import pytest
from selenium.webdriver.support import expected_conditions as EC

from pages.saucedemo.login_page import LoginPage


@pytest.fixture
def login_page(driver):
    """为每条登录测试准备登录页，浏览器由 driver fixture 负责关闭。"""
    page = LoginPage(driver)
    page.open_page()
    return page


class TestSauceDemoLogin:
    def test_login_success(self, login_page):
        login_page.login("standard_user", "secret_sauce")

        # 登录后页面会跳转，先等待 URL 状态再做断言。
        login_page.wait.until(EC.url_contains("/inventory.html"))
        assert login_page.driver.current_url.endswith("/inventory.html")

    def test_locked_out_user(self, login_page):
        login_page.login("locked_out_user", "secret_sauce")

        assert "locked out" in login_page.get_error_result().lower()