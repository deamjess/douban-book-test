import pytest
from ..page.book_list_page import BookListPage
from ..page.book_detail_page import BookDetailPage
from ..utils.screenshot import save_screenshot


def test_title_screenshot(driver):
    page = BookListPage(driver)
    page.open("https://book.douban.com/tag/小说")

    title = page.get_first_book_title()

    try:
        # 输入错误信息，触发截图
        assert "长安" in title
    except AssertionError as e:
        save_screenshot(driver, "title_assert_fail")
        raise e  # 让 pytest 报错继续显示