#实现跳转和点击评论

import pytest
from ..page.book_search_page import SearchPage
from ..page.book_list_page import BookListPage
from ..page.book_detail_page import BookDetailPage

@pytest.mark.parametrize("keyword",["三体"])
def test_click_book_and_view_comments(driver,keyword):
    search = SearchPage(driver)
    list_page = BookListPage(driver)
    detail_page = BookDetailPage(driver)
    list_page.open("https://search.douban.com/book/subject_search?cat=1001")
    search.search_book(keyword)

    #点击搜索结果中标题包含”三体“的图书
    list_page.click_book_by_title("三体")
    #点击更多短评
    detail_page.click_view_more_comments()

    assert "comments" in driver.current_url or "短评" in driver.title