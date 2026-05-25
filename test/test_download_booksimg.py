import time

import pytest
from ..page.book_detail_page import BookDetailPage
from ..page.book_list_page import BookListPage

# 测试分页下载图书封面图像
def test_download_all_book_cover(driver):
    book_detail = BookDetailPage(driver)
    book_list = BookListPage(driver)

    # 打开网页
    book_detail.open("https://book.douban.com/tag/%E5%B0%8F%E8%AF%B4")

    max_page = 3

    for page in range(max_page):
        # 点击第一页中的第一本书
        book_list.click_first_book()

        # 获取当前书籍标题，用作封面文件名
        title = book_detail.get_book_title()
        #推导式，希望以后还看得懂
        sanitized_title = "".join(c for c in title if c.isalnum())[:20]

        # 下载封面图，避免重名覆盖
        book_detail.download_cover_image(filename=f"{sanitized_title}_{page+1}.jpg")

        driver.back()
        time.sleep(1)

        if page < max_page - 1:
            if book_list.is_next_page_button_exist():
                book_list.click_next_page()
                time.sleep(1)
        else:
            print("没有下一页，提前停止")
            break
