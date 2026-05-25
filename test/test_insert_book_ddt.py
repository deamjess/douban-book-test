"""
数据库插入参数化测试
"""
import pytest
from ..utils.db_handler import DBHandler

book_samples = [
    {"title": "活着", "author": "余华", "rating": 9.2, "cover_url": "urlA"},
    {"title": "三体", "author": "刘慈欣", "rating": 8.7, "cover_url": "urlB"},
    {"title": "无效书名", "author": None, "rating": 5.0, "cover_url": "urlC"},
    {"title": "", "author": "匿名", "rating": 0, "cover_url": "urlD"},
]


@pytest.mark.parametrize("book", book_samples)
def test_insert_book_ddt(book):
    try:
        db = DBHandler()
        db.insert_book(
            title=book["title"] if book["title"] else "未命名",
            author=book["author"] if book["author"] else "未知",
            rating=book["rating"],
            cover_url=book["cover_url"],
        )
        # 验证插入成功：查询所有记录
        all_books = db.query_all_books()
        titles = [row[1] for row in all_books]
        expected_title = book["title"] if book["title"] else "未命名"
        assert expected_title in titles, f"书籍《{expected_title}》未成功插入数据库"
    except Exception as e:
        pytest.fail(f"插入书籍《{book['title']}》失败：{e}")
    finally:
        db.close()
