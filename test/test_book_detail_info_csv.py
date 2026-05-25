import csv
import os
import time
from ..page.book_list_page import BookListPage
from ..page.book_detail_page import BookDetailPage

def test_save_books_with_detail(driver):
    list_page = BookListPage(driver)
    detail_page = BookDetailPage(driver)

    list_page.open("https://book.douban.com/tag/小说")

    all_data = []
    max_pages = 3

    for page in range(max_pages):
        book_elements = list_page.get_book_elements()

        if not book_elements:
            print(f"第{page + 1}页无书，跳过")
            break
        #爬取第一本
        book_element = book_elements[0]
        link = book_element.get_attribute("href")
        book_element.click()

        # 详情页提取
        title = detail_page.get_book_title()
        info = detail_page.get_book_info()
        intro = detail_page.get_book_intro()

        all_data.append([title, info, intro, link])
        driver.back()
        time.sleep(1)

        if page < max_pages - 1:
            if list_page.is_next_page_button_exist():
                list_page.click_next_page()
                time.sleep(2)
            else:
                print("没有下一页，提前停止")
                break

    csv_path = os.path.join(os.path.dirname(__file__), "./test/csv/book_detail_data.csv")
    os.makedirs(os.path.dirname(csv_path), exist_ok=True)

    with open(csv_path, mode="w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["书名", "出版信息", "简介", "详情页链接"])
        writer.writerows(all_data)

    print(f"已写入 {len(all_data)} 本图书详情信息")
