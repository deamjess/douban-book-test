import requests
from ..page.book_list_page import BookListPage
from ..page.book_detail_page import BookDetailPage
import os

def test_download_book_cover(driver):
    # 打开图书列表页
    list_page = BookListPage(driver)
    list_page.open("https://book.douban.com/tag/小说")

    # 点击第一本图书，进入详情页
    list_page.click_first_book()

    # 初始化图书详情页
    detailpage = BookDetailPage(driver)

    # 获取图书标题
    title = detailpage.get_book_title()
    print(f"图书标题：{title}")

    # 获取封面图片 URL
    img_url = detailpage.get_cover_image_url()
    print(f"书籍图片 URL：{img_url}")

    # 下载图片
    response = requests.get(img_url)

    # 创建 screenshots 文件夹（如果不存在）
    folder = "screenshots"
    if not os.path.exists(folder):
        os.makedirs(folder)

    # 拼接保存路径
    file_path = os.path.join(folder, "cover.jpg")

    # 保存图片到本地
    with open(file_path, "wb") as f:
        f.write(response.content)

    print(f"图片已保存到：{file_path}")
