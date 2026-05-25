import pytest
import csv
import os

from ..page.book_list_page import BookListPage
from ..page.book_detail_page import BookDetailPage

#定义参数化数据源
@pytest.mark.parametrize("url",[
    "https://book.douban.com/tag/%E5%B0%8F%E8%AF%B4",
    "https://book.douban.com/tag/文学",
    "https://book.douban.com/tag/历史"
])
def test_book_parametrized(driver,url):
    list_page = BookListPage(driver)
    detail_page = BookDetailPage(driver)
    #打开网页
    list_page.open(url)
    title = list_page.click_first_book()
    #获取图书信息
    book_title = detail_page.get_book_title()
    book_info = detail_page.get_book_info()
    book_intro = detail_page.get_book_intro()

    print(f"当前图书:{title}")

    #写入csv文件
    file_path = "csv/book_title"
    exist = os.path.exists(file_path)

    with open(file_path,mode="a",encoding="utf-8-sig",newline="") as file:
        writer = csv.writer(file)
        if not exist:
            writer.writerow(["标题", "出版信息", "简介"])
        writer.writerow([book_title, book_info, book_intro])