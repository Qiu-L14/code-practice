from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)
driver.get("https://www.saucedemo.com/")
wait.until(EC.visibility_of_element_located((By.ID,"user-name"))).send_keys("standard_user")
wait.until(EC.visibility_of_element_located((By.ID,"password"))).send_keys("secret_sauce")
wait.until(EC.visibility_of_element_located((By.ID,"login-button"))).click()


input("测试结束。检查完页面后按回车关闭浏览器...")

driver.quit()