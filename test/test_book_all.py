import pytest
from ..page.book_detail_page import BookDetailPage
from ..page.book_list_page import BookListPage

def test_book_all(driver):
    """
    测试流程：
    1. 打开书籍列表页
    2. 点击第一本书，进入详情页
    3. 获取书名、书籍信息、简介
    4. 断言书名不为空，信息和简介也能正常获取
    5. 下载封面图片，保存到 screenshots 文件夹
    """
    list_page = BookListPage(driver)
    list_page.open("https://book.douban.com/tag/小说")
    list_page.click_first_book()

    detail_page = BookDetailPage(driver)
    title = detail_page.get_book_title()
    info = detail_page.get_book_info()
    intro = detail_page.get_book_intro()

    # 断言书名不为空
    assert title.strip() != "", "书名不应该为空"
    # 断言信息和简介长度大于0，表示成功获取内容
    assert len(info.strip()) > 0, "书籍信息不能为空"
    assert len(intro.strip()) > 0, "书籍简介不能为空"

    # 调用封面图片下载方法
    detail_page.download_cover_image()
