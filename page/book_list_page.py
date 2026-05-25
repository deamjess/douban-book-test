"""
图书列表页面
"""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from ..base.base_list_page import BaseListPage


class BookListPage(BaseListPage):

    def open(self, url):
        self.driver.get(url)

    def click_sort_by_rating(self):
        sort_rating = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, 'a[href*="type=S"]'))
        )
        sort_rating.click()

    def get_first_book_title(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, ".subject-item h2 a"))
        ).text

    def get_top_ratings(self, count=10):
        rating_elements = WebDriverWait(self.driver, 10).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, ".rating_nums"))
        )
        ratings = []
        for el in rating_elements[:count]:
            try:
                ratings.append(float(el.text.strip()))
            except ValueError:
                ratings.append(0.0)
        return ratings

    def is_next_page_button_exist(self):
        try:
            WebDriverWait(self.driver, 5).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, ".next a"))
            )
            return True
        except:
            return False

    def click_next_page(self):
        next_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".next a"))
        )
        next_button.click()

    def click_first_book(self):
        first_book_link = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, ".subject-item h2 a"))
        )
        title = first_book_link.text.strip()
        first_book_link.click()
        return title

    def get_ratings(self):
        rating_elements = self.finds(By.CLASS_NAME, "rating_nums")
        return [e.text.strip() for e in rating_elements]

    def get_books_info(self):
        items = self.finds(By.CSS_SELECTOR, "li.subject-item")
        books = []
        for item in items:
            try:
                title_el = item.find_element(By.CSS_SELECTOR, "div.info > h2 > a")
                title = title_el.get_attribute("title").strip()
                link = title_el.get_attribute("href")
                pub_info = item.find_element(By.CSS_SELECTOR, "div.pub").text.strip()
                author = pub_info.split("/")[0].strip() if pub_info else "未知作者"
                try:
                    rating = float(item.find_element(By.CSS_SELECTOR, ".rating_nums").text.strip())
                except:
                    rating = 0.0
                cover_url = item.find_element(By.CSS_SELECTOR, "div.pic > a > img").get_attribute("src")
                books.append({
                    "title": title,
                    "author": author,
                    "rating": rating,
                    "cover_url": cover_url,
                    "link": link,
                })
            except Exception as e:
                print(f"解析搜索结果时出错: {e}")
                continue
        return books

    def get_book_elements(self):
        return self.finds(By.CSS_SELECTOR, ".subject-item h2 a")

    def get_book_current(self):
        book_items = self.finds(By.CSS_SELECTOR, ".subject-item")
        books = []
        for item in book_items:
            try:
                title_el = item.find_element(By.CSS_SELECTOR, "h2 a")
                title = title_el.text.strip()
            except:
                title_el = None
                title = "无标题"
            try:
                rating = item.find_element(By.CLASS_NAME, "rating_nums").text.strip()
            except:
                rating = "无评分"
            books.append({
                "title": title,
                "rating": rating,
                "element": title_el
            })
        return books

    def click_book_by_title(self, title_keyword):
        books = self.finds(By.CSS_SELECTOR, "div.title a")
        for book in books:
            if title_keyword in book.text:
                book.click()
                break
        WebDriverWait(self.driver, 10).until(lambda d: title_keyword in d.title)
        if "series" in self.driver.current_url:
            print("进入的是丛书页，准备点击第一本书...")
            first_book = WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "li.subject-item a"))
            )
            first_book.click()
            WebDriverWait(self.driver, 10).until(lambda d: title_keyword in d.title)
