import pytest
from pathlib import Path
import csv
from ..page.book_list_page import BookListPage
from ..page.book_search_page import SearchPage

# 获取当前测试文件所在目录
TEST_DIR = Path(__file__).parent
CSV_PATH = TEST_DIR / "csv" / "books.csv"


def get_books_data():
    """读取CSV测试数据"""
    with open(CSV_PATH, encoding='utf-8-sig') as f:  # 使用utf-8-sig处理BOM
        return list(csv.DictReader(f))


@pytest.mark.parametrize("book", get_books_data())
def test_books_get(driver, book):
    """测试图书搜索功能"""
    # 初始化页面对象
    list_page = BookListPage(driver)
    search_page = SearchPage(driver)

    # 获取书名作为搜索关键词
    keyword = book["书名"]  # 直接使用"书名"字段

    # 操作流程
    list_page.open("https://book.douban.com/")
    search_page.search_book(keyword)

    # # 获取搜索结果的第一本书标题
    # first_title = list_page.get_first_book_title()
    #
    # # 断言搜索结果是否包含关键词
    # assert keyword in first_title, f"搜索结果中未找到'{keyword}'，实际结果：'{first_title}'"