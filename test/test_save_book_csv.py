from ..page.book_detail_page import BookDetailPage
from ..page.book_list_page import BookListPage
import csv

def test_save_book_csv(driver):
    book_page = BookDetailPage(driver)
    book_list_page = BookListPage(driver)
    book_page.open("https://book.douban.com/tag/小说")
    book_list_page.click_sort_by_rating()

    all_books = []

    books = book_list_page.get_book_current()
    all_books.extend(books)

    with open("csv/books.csv", mode="w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["标题","评分"])
        writer.writerow(all_books)