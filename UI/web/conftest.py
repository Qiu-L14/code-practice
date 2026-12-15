import pytest

from framework.driver_factory import DriverFactory


@pytest.fixture
def driver():
    browser = DriverFactory.create_driver()

    try:
        yield browser
    finally:
        browser.quit()