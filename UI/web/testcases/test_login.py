# testcases/test_login.py
import pytest
import os
from pages.login_page import LoginPage
from common.tools import GetLog
from framework.driver_factory import DriverFactory
from config.config import REPORT_PATH

logger = GetLog.get_logger()


class TestLogin:
    """登录模块测试用例类"""

    def setup_method(self):
        """前置：每条用例前初始化浏览器和页面对象"""
        self.driver = DriverFactory.create_driver()
        self.login_page = LoginPage(self.driver)
        self.login_page.open_page()

    def teardown_method(self):
        """后置：每条用例后关闭浏览器"""
        self.driver.quit()

    def test_login_success(self):
        """测试用例：登录成功"""
        # 1. 测试数据
        username = "13800138000"
        password = "123456"
        expect = "13800138000"

        try:
            # 2. 调用业务方法
            self.login_page.login(username, password)
            # 3. 获取实际结果
            actual = self.login_page.get_success_result()
            logger.info(f"登录成功用例，实际结果：{actual}")
            # 4. 断言
            assert expect == actual
        except AssertionError as e:
            # 断言失败自动截图
            screenshot_path = os.path.join(REPORT_PATH, "login_success_fail.png")
            self.login_page.get_screenshot(screenshot_path)
            logger.error(f"登录成功用例断言失败，错误：{str(e)}，截图已保存")
            raise e

    def test_login_pwd_error(self):
        """测试用例：密码错误登录失败"""
        # 1. 测试数据
        username = "13800138000"
        password = "error_pwd"
        expect = "密码错误"

        try:
            # 2. 调用业务方法
            self.login_page.login(username, password)
            # 3. 获取实际结果
            actual = self.login_page.get_error_result()
            logger.info(f"密码错误用例，实际结果：{actual}")
            # 4. 断言（包含关系，适配长文本提示）
            assert expect in actual
        except AssertionError as e:
            screenshot_path = os.path.join(REPORT_PATH, "login_pwd_error_fail.png")
            self.login_page.get_screenshot(screenshot_path)
            logger.error(f"密码错误用例断言失败，错误：{str(e)}，截图已保存")
            raise e