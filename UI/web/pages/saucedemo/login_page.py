# pages/login_page.py
from selenium.webdriver.common.by import By
from framework.base_page import BasePage


from config.saucedemo import BASE_URL

class LoginPage(BasePage):
    """登录页面对象类"""

    # ===== 页面元素定位（属性） =====
    # 用户名输入框
    username_input = (By.ID, "user-name")
    # 密码输入框
    password_input = (By.ID, "password")
    # 登录按钮
    login_btn = (By.ID, "login-button")
    # 登录成功后用户名显示
    # success_text = (By.CSS_SELECTOR, ".user-name")
    # 登录失败提示信息
    error_msg = (By.CSS_SELECTOR, '[data-test="error"]')

    # ===== 页面业务操作（方法） =====
    def open_page(self):
        """打开登录页面"""
        self.driver.get(BASE_URL)

    def login(self, username, password):
        """
        登录操作
        :param username: 账号
        :param password: 密码
        """
        self.input_text(self.username_input, username)
        self.input_text(self.password_input, password)
        self.click(self.login_btn)

    def get_success_result(self):
        """获取登录成功的结果文本"""
        return self.get_element_text(self.success_text)

    def get_error_result(self):
        """获取登录失败的提示文本"""
        return self.get_element_text(self.error_msg)