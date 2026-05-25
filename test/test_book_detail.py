import pytest
import time
from ..page.book_list_page import BookListPage
from ..page.book_detail_page import BookDetailPage

def test_click_first_book_detail(driver):
    # 打开图书列表页
    list_page = BookListPage(driver)
    list_page.open("https://book.douban.com/tag/小说")

    # 点击第一本书，进入详情页
    list_page.click_first_book()

    # 初始化详情页对象，提取书籍信息
    detail_page = BookDetailPage(driver)
    title = detail_page.get_book_title()
    info = detail_page.get_book_info()
    intro = detail_page.get_book_intro()

    # 打印信息，便于调试
    print("\n--- 图书详情信息 ---")
    print(f"📖 标题：{title}")
    print(f"📚 出版信息：{info}")
    print(f"📝 简介：{intro}\n")

    # 简单断言，验证数据是否获取成功
    assert title != "", "标题不能为空"
    assert info != "", "出版信息不能为空"
    assert intro != "", "简介不能为空"
