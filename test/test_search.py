from ..page.book_search_page import SearchPage

def test_title_contains_keyword(driver):
    keyword = "三体"
    search_page = SearchPage(driver)
    search_page.open("https://book.douban.com/")

    # 搜索关键字
    search_page.search_book(keyword)

    # 获取搜索结果标题列表
    titles = search_page.get_search_result_titles()

    print("搜索结果书名列表：", titles)

    # 断言搜索结果中至少有一本书名包含关键词
    result = any(keyword in title for title in titles)
    print(f"是否包含关键词 [{keyword}]：", result)
    assert result, f"搜索结果中未找到包含关键词 [{keyword}] 的书籍"
