import csv
import pytest
from ..page.book_detail_page import BookDetailPage
from pathlib import Path

#读取csv文件
def get_book_from_csv():
    csv_path = Path(__file__).parent / "csv" / "books_to_check.csv"

    with open(csv_path,encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        return [(row["书名"], row["详情页链接"]) for row in reader]

@pytest.mark.parametrize("book_name,url",get_book_from_csv())
def test_book_details(driver,book_name,url):
    detail_page = BookDetailPage(driver)
    detail_page.open(url)

    #获取页面数据
    title = detail_page.get_book_title()
    info = detail_page.get_book_info()
    intro = detail_page.get_book_intro()

    #断言
    assert book_name in title
    assert info != ""
    assert intro != ""