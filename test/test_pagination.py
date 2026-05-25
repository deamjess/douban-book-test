import time
import pytest
from ..page.book_search_page import SearchPage

def test_paginate(driver):
    search_page = SearchPage(driver)
    search_page.open("https://book.douban.com/")
    keyword = "小说"
    search_page.search_book(keyword)
    # 用于储存标题
    all_titles = []

    for page_num in range(1, 4):  # 最多翻3页
        titles = search_page.get_search_result_titles()
        all_titles.extend(titles)
        print(f"第 {page_num} 页，抓取到 {len(titles)} 本书")

        if not search_page.has_next_page():
            break  # 没有下一页了，提前退出
        search_page.click_next_page()
        time.sleep(2)

    print("\n--- 所有书名如下 ---")
    for idx, title in enumerate(all_titles, start=1):
        print(f"{idx}. {title}")

    assert len(all_titles) > 0