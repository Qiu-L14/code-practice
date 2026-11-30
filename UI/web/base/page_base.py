# base/base_page.py
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from common.tools import GetLog

logger = GetLog.get_logger()


class BasePage:
    def __init__(self, driver, timeout=10):
        """
        基类初始化
        :param driver: 浏览器驱动对象
        :param timeout: 显式等待默认超时时间
        """
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(self.driver, self.timeout)

    def find_element(self, locator):
        """定位单个元素，内置显式等待+异常日志"""
        try:
            element = self.wait.until(EC.presence_of_element_located(locator))
            logger.info(f"元素定位成功：{locator}")
            return element
        except Exception as e:
            logger.error(f"元素定位失败：{locator}，错误信息：{str(e)}")
            raise e

    def click(self, locator):
        """点击元素"""
        try:
            self.find_element(locator).click()
            logger.info(f"点击元素成功：{locator}")
        except Exception as e:
            logger.error(f"点击元素失败：{locator}，错误信息：{str(e)}")
            raise e

    def input_text(self, locator, text):
        """输入文本，先清空再输入"""
        try:
            element = self.find_element(locator)
            element.clear()
            element.send_keys(text)
            logger.info(f"元素输入文本成功：{locator}，输入值：{text}")
        except Exception as e:
            logger.error(f"元素输入文本失败：{locator}，错误信息：{str(e)}")
            raise e

    def get_element_text(self, locator):
        """获取元素文本"""
        try:
            text = self.find_element(locator).text.strip()
            logger.info(f"获取元素文本成功：{locator}，文本值：{text}")
            return text
        except Exception as e:
            logger.error(f"获取元素文本失败：{locator}，错误信息：{str(e)}")
            raise e

    def switch_window(self, index=1):
        """切换多窗口，默认切换到第2个窗口"""
        try:
            handles = self.driver.window_handles
            self.driver.switch_to.window(handles[index])
            logger.info(f"切换窗口成功，切换到第 {index+1} 个窗口")
        except Exception as e:
            logger.error(f"切换窗口失败，错误信息：{str(e)}")
            raise e

    def switch_iframe(self, frame_reference):
        """切换 iframe"""
        try:
            self.wait.until(EC.frame_to_be_available_and_switch_to_it(frame_reference))
            logger.info(f"切换 iframe 成功：{frame_reference}")
        except Exception as e:
            logger.error(f"切换 iframe 失败：{frame_reference}，错误信息：{str(e)}")
            raise e

    def get_screenshot(self, file_path):
        """页面截图"""
        try:
            self.driver.save_screenshot(file_path)
            logger.info(f"截图成功，保存路径：{file_path}")
        except Exception as e:
            logger.error(f"截图失败，错误信息：{str(e)}")
            raise e