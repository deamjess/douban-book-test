from ..utils.db_handler import DBHandler
from ..page.book_list_page import BookListPage

def test_save_books_to_db(driver):
    list_page = BookListPage(driver)
    list_page.open("https://book.douban.com/tag/%E5%B0%8F%E8%AF%B4")

    # 获取所有图书信息（列表，每本书是字典）
    books_info = list_page.get_books_info()

    # 初始化数据库工具
    db = DBHandler()

    # 遍历每本书，插入数据库
    for info in books_info:
        title = info.get('title', '未知标题')
        author = info.get('author', '未知作者')
        rating = info.get('rating', 0.0)
        cover_url = info.get('cover_url', '')

        db.insert_book(
            title=title,
            author=author,
            rating=rating,
            cover_url=cover_url
        )