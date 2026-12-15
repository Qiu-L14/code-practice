from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from common.tools import GetLog

logger = GetLog.get_logger()


class BasePage:
    def __init__(self, driver, timeout=10):
        """Initialize the page object with a driver and wait timeout."""
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(self.driver, self.timeout)

    def find_element(self, locator):
        """Locate one element after it is present in the DOM."""
        try:
            element = self.wait.until(EC.presence_of_element_located(locator))
            logger.info(f"元素定位成功：{locator}")
            return element
        except Exception as e:
            logger.error(f"元素定位失败：{locator}，错误信息：{str(e)}")
            raise e

    def click(self, locator):
        """Click an element."""
        try:
            self.find_element(locator).click()
            logger.info(f"点击元素成功：{locator}")
        except Exception as e:
            logger.error(f"点击元素失败：{locator}，错误信息：{str(e)}")
            raise e

    def input_text(self, locator, text):
        """Clear an element and enter text."""
        try:
            element = self.find_element(locator)
            element.clear()
            element.send_keys(text)
            logger.info(f"元素输入文本成功：{locator}，输入值：{text}")
        except Exception as e:
            logger.error(f"元素输入文本失败：{locator}，错误信息：{str(e)}")
            raise e

    def get_element_text(self, locator):
        """Return an element's stripped text."""
        try:
            text = self.find_element(locator).text.strip()
            logger.info(f"获取元素文本成功：{locator}，文本值：{text}")
            return text
        except Exception as e:
            logger.error(f"获取元素文本失败：{locator}，错误信息：{str(e)}")
            raise e

    def switch_window(self, index=1):
        """Switch to a browser window by its index."""
        try:
            handles = self.driver.window_handles
            self.driver.switch_to.window(handles[index])
            logger.info(f"切换窗口成功，切换到第 {index + 1} 个窗口")
        except Exception as e:
            logger.error(f"切换窗口失败，错误信息：{str(e)}")
            raise e

    def switch_iframe(self, frame_reference):
        """Switch to an iframe after it becomes available."""
        try:
            self.wait.until(
                EC.frame_to_be_available_and_switch_to_it(frame_reference)
            )
            logger.info(f"切换 iframe 成功：{frame_reference}")
        except Exception as e:
            logger.error(f"切换 iframe 失败：{frame_reference}，错误信息：{str(e)}")
            raise e

    def get_screenshot(self, file_path):
        """Save a screenshot of the current browser page."""
        try:
            self.driver.save_screenshot(file_path)
            logger.info(f"截图成功，保存路径：{file_path}")
        except Exception as e:
            logger.error(f"截图失败，错误信息：{str(e)}")
            raise e
