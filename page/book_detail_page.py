import os
import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from ..base.base_page import BasePage

class BookDetailPage(BasePage):

    # 初始化，继承 BasePage
    def __init__(self, driver):
        super().__init__(driver)

    # 验证页面标题中是否包含预期书名，用于确认详情页是否打开
    def is_title_contains(self, expected_title):
        WebDriverWait(self.driver, 10).until(
            EC.title_contains(expected_title)
        )
        return expected_title in self.driver.title

    # 获取图书详情页书名
    def get_book_title(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "#wrapper h1 span"))
        ).text

    # 获取图书基本出版信息（出版社、出版年等）
    def get_book_info(self):
        info_element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "#info"))
        )
        return info_element.text

    # 获取图书封面图片的 URL 地址
    def get_cover_image_url(self):
        img_element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "#mainpic img"))
        )
        return img_element.get_attribute("src")

    # 获取图书简介内容
    def get_book_intro(self):
        intro_element = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".intro"))
        )
        return intro_element.text.strip()

    # 下载图书封面图，并保存到指定文件夹
    def download_cover_image(self, folder="screenshots", filename="book_cover.jpg"):

        os.makedirs(folder, exist_ok=True)  # 创建文件夹（若不存在）

        url = self.get_cover_image_url()  # 获取封面图链接
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()  # 抛出 HTTPError 异常（如果状态码非200）
        except Exception as e:
            print(f"❌ 下载失败，图片请求异常：{e}")
            return None

        path = os.path.join(folder, filename)
        with open(path, "wb") as f:
            f.write(response.content)

        print(f"✅ 封面下载成功，保存至：{path}")
        return path

    def click_view_more_comments(self):
        view_more = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href*='comments']"))
        )
        view_more.click()

        # 等待页面跳转到评论页（通过 URL 或 title 判断）
        WebDriverWait(self.driver, 10).until(
            lambda d: "comments" in d.current_url or "短评" in d.title
        )
