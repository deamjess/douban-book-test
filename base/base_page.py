import os
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:
    # 打开页面
    def __init__(self, driver):
        self.driver = driver

    # 打开指定 URL
    def open(self, url):
        """打开页面"""
        self.driver.get(url)

    # 显式等待元素出现并返回该元素
    def find(self, by, locator, timeout=10):
        """等待元素出现在 DOM 中并返回"""
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located((by, locator))
            )
        except TimeoutException:
            raise

    # 显式等待多个元素出现并返回元素列表
    def finds(self, by, locator, timeout=10):
        """等待多个元素出现在 DOM 中"""
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_all_elements_located((by, locator))
            )
        except TimeoutException:
            raise

    # 等待元素可见并返回该元素
    def find_visible(self, by, locator, timeout=10):
        """等待元素可见"""
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located((by, locator))
            )
        except TimeoutException:
            raise

    # 等待元素可见后点击
    def click(self, by, locator, timeout=10):
        """等待元素可见并点击"""
        element = self.find_visible(by, locator, timeout)
        element.click()

    # 等待元素可见后输入文本
    def input(self, by, locator, text, timeout=10):
        """等待元素可见并输入文本"""
        element = self.find_visible(by, locator, timeout)
        element.clear()
        element.send_keys(text)

    # 等待元素可见后获取文本
    def get_text(self, by, locator, timeout=10):
        """等待元素可见并获取文本"""
        element = self.find_visible(by, locator, timeout)
        return element.text
