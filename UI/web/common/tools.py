# common/tools.py
import os
from selenium import webdriver
from config.config import BASE_URL, LOG_PATH
import logging
import time
import json

class DriverUtil:
    """浏览器驱动工具类"""
    @classmethod
    def get_driver(cls, browser="chrome"):
        """
        获取浏览器驱动对象
        :param browser: 浏览器类型，支持 chrome/firefox/edge
        """
        browser = browser.lower()
        if browser == "chrome":
            driver = webdriver.Chrome()
        elif browser == "firefox":
            driver = webdriver.Firefox()
        elif browser == "edge":
            driver = webdriver.Edge()
        else:
            raise ValueError(f"不支持的浏览器类型：{browser}")
        
        driver.maximize_window()
        driver.get(BASE_URL)
        return driver

    @classmethod
    def quit_driver(cls, driver):
        """关闭浏览器驱动"""
        if driver:
            driver.quit()
class GetLog:
    """日志工具类"""
    logger = None

    @classmethod
    def get_logger(cls):
        if cls.logger is None:
            # 1. 创建日志器
            cls.logger = logging.getLogger("web_auto")
            cls.logger.setLevel(logging.INFO)

            # 2. 避免重复添加处理器
            if not cls.logger.handlers:
                # 控制台处理器
                sh = logging.StreamHandler()
                sh.setLevel(logging.INFO)

                # 文件处理器
                log_file = os.path.join(LOG_PATH, f"web_auto_{time.strftime('%Y%m%d')}.log")
                fh = logging.FileHandler(log_file, encoding="utf-8")
                fh.setLevel(logging.INFO)

                # 3. 日志格式
                fmt = "%(asctime)s - %(filename)s[line:%(lineno)d] - %(levelname)s: %(message)s"
                formatter = logging.Formatter(fmt)
                sh.setFormatter(formatter)
                fh.setFormatter(formatter)

                # 4. 添加处理器
                cls.logger.addHandler(sh)
                cls.logger.addHandler(fh)

        return cls.logger
def read_json_data(file_name):
    """
    读取 JSON 测试数据，转换为列表套元组格式
    :param file_name: data 目录下的文件名
    :return: 列表套元组的测试数据
    """
    file_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", file_name)
    result_list = []
    
    with open(file_path, "r", encoding="utf-8") as f:
        json_data = json.load(f)
    
    for item in json_data:
        # 将字典的值转为元组，按顺序对应参数化的形参
        result_list.append(tuple(item.values()))
    
    return result_list