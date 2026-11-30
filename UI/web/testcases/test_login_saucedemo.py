from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from common.tools import DriverUtil


class TestSauceDemoLogin:
    def setup_method(self):
        self.driver = DriverUtil.get_driver()
        self.login_page = LoginPage(self.driver)
        self.login_page.open_page()

    def teardown_method(self):
        DriverUtil.quit_driver(self.driver)

    def test_login_success(self):
        self.login_page.login("standard_user", "secret_sauce")

        WebDriverWait(self.driver, 10).until(
            EC.url_contains("/inventory.html")
        )
        assert self.driver.current_url.endswith("/inventory.html")

    def test_locked_out_user(self):
        self.login_page.login("locked_out_user", "secret_sauce")
        assert "locked out" in self.login_page.get_error_result().lower()