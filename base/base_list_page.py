from .base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BaseListPage(BasePage):
    """通用的图书列表页：具备翻页、获取书籍信息等共性功能"""

    def get_books_info(self):
        """获取当前页所有图书信息"""
        items = self.finds(By.CSS_SELECTOR, ".subject-item")
        books = []
        for item in items:
            try:
                title_el = item.find_element(By.CSS_SELECTOR, "h2 a")
                title = title_el.text.strip()
                link = title_el.get_attribute("href")
            except:
                title, link = "无标题", None

            try:
                rating = item.find_element(By.CLASS_NAME, "rating_nums").text.strip()
            except:
                rating = "暂无评分"

            books.append({
                "title": title,
                "rating": rating,
                "link": link,
                "element": title_el if link else None
            })

        return books

    def has_next_page(self):
        try:
            next_btn = self.driver.find_element(By.CLASS_NAME, 'next')
            return next_btn.is_enabled() and 'disabled' not in next_btn.get_attribute('class')
        except:
            return False

    def click_next_page(self):
        next_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.CLASS_NAME, "next"))
        )
        next_btn.click()
