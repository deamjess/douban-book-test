from ..page.book_list_page import BookListPage
from ..base.base_page import BasePage

def test_book_rings(driver):
    page = BookListPage(driver)
    page.open("https://book.douban.com/tag/%E5%B0%8F%E8%AF%B4?type=")

    #获取评分
    ratings = page.get_ratings()

    print("评分数据:\n"+"\n".join(ratings))
