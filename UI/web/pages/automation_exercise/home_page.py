from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from config.automation_exercise import BASE_URL
from framework.base_page import BasePage


class HomePage(BasePage):
    """Automation Exercise home page."""

    header = (By.CSS_SELECTOR, "header")
    navigation_links = (
        By.CSS_SELECTOR,
        'header [href="/"], header [href="/products"], '
        'header [href="/view_cart"], header [href="/login"]',
    )
    required_navigation_labels = ("Home", "Products", "Cart", "Signup / Login")

    def open_page(self):
        self.driver.get(BASE_URL)
        self.wait.until(EC.title_is("Automation Exercise"))
        self.wait.until(EC.visibility_of_element_located(self.header))
        self.wait.until(self._has_required_navigation)

    def get_navigation_labels(self):
        return self._visible_navigation_labels(self.driver)

    def _has_required_navigation(self, driver):
        labels = self._visible_navigation_labels(driver)
        return all(
            any(required in label for label in labels)
            for required in self.required_navigation_labels
        )

    def _visible_navigation_labels(self, driver):
        return [
            element.text.strip()
            for element in driver.find_elements(*self.navigation_links)
            if element.is_displayed() and element.text.strip()
        ]
