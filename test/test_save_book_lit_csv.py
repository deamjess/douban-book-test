import csv
import os
import time
from ..page.book_list_page import BookListPage
from ..page.book_detail_page import BookDetailPage

def test_save_books_from_pages(driver):
    list_page = BookListPage(driver)
    detail_page = BookDetailPage(driver)

    list_page.open("https://book.douban.com/tag/小说")

    all_data = []
    max_pages = 3

    for page in range(max_pages):
        book_elements = list_page.get_book_elements()

        for i in range(min(3,len(book_elements))):
            # 每次刷新元素引用（否则会变 stale）
            book_elements = list_page.get_book_elements()
            book_title = book_elements[i].text.strip()
            link = book_elements[i].get_attribute("href")
            book_elements[i].click()

            # 切换到详情页提取信息
            title = detail_page.get_book_title()
            info = detail_page.get_book_info()
            intro = detail_page.get_book_intro()

            all_data.append([title, info, intro, link])
            driver.back()
            time.sleep(1)  # 等待页面加载

        # 翻页
        if list_page.is_next_page_button_exist():
            list_page.click_next_page()
            time.sleep(2)
        else:
            break

    # 保存到 CSV
    csv_path = os.path.join(os.path.dirname(__file__), "./test/csv/book_detail_data.csv")
    os.makedirs(os.path.dirname(csv_path), exist_ok=True)

    with open(csv_path, mode="w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["书名", "出版信息", "简介", "详情页链接"])
        writer.writerows(all_data)

    print(f"已写入 {len(all_data)} 本图书详情信息")
