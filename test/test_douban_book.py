import sys
import os
import pytest

from ..page.book_list_page import BookListPage
from ..page.book_detail_page import BookDetailPage


def test_click_first_book_and_enter_detail(driver):
    list_page = BookListPage(driver)
    list_page.open("https://book.douban.com/tag/小说")

    first_title = list_page.click_first_book()

    detail_page = BookDetailPage(driver)
    assert detail_page.is_title_contains(first_title)
