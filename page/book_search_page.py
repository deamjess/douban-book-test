"""
搜索页面
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from ..base.base_page import BasePage


class SearchPage(BasePage):
    def search_book(self, keyword):
        input_box = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.NAME, 'search_text'))
        )
        input_box.clear()
        input_box.send_keys(keyword)
        search_btn = self.driver.find_element(By.CLASS_NAME, "inp-btn")
        search_btn.click()

    def get_search_result_titles(self):
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, "title"))
        )
        elements = self.driver.find_elements(By.CLASS_NAME, "title")
        return [e.text.strip() for e in elements if e.text.strip()]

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
