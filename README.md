# 豆瓣图书自动化测试项目

基于 Python + Selenium + Pytest + Page Object 模式的豆瓣图书自动化测试框架。

## 项目结构

```
pom_douban_book/
├── conftest.py               # pytest 全局配置（driver fixture + 失败截图）
├── requirements.txt           # 依赖列表
├── base/
│   ├── base_page.py           # 基础页面类（查找/点击/输入/等待）
│   └── base_list_page.py      # 列表页基类（翻页/获取书籍）
├── page/
│   ├── book_search_page.py    # 搜索页面
│   ├── book_list_page.py      # 图书列表页
│   └── book_detail_page.py    # 图书详情页
├── test/
│   ├── csv/                   # 测试数据
│   ├── test_search.py         # 搜索测试
│   ├── test_douban_book.py    # 点击进入详情
│   ├── test_book_detail.py    # 获取详细信息
│   ├── test_book_parametrized.py  # 参数化测试
│   ├── test_pagination.py     # 分页测试
│   ├── test_save_books_to_db.py   # 保存到数据库
│   ├── test_books_from_csv.py     # CSV数据驱动
│   ├── test_view_more_comments.py # 查看评论
│   └── ...                    # 更多测试用例
└── utils/
    ├── db_handler.py          # SQLite 数据库操作
    └── screenshot.py          # 截图工具
```

## 安装依赖

```bash
pip install -r requirements.txt
```

## 运行测试

```bash
# 运行所有测试
pytest

# 运行特定测试
pytest test/test_search.py -v

# 参数化运行
pytest test/test_book_parametrized.py -v
```

## 技术栈

- **Selenium** - 浏览器自动化
- **Pytest** - 测试框架（fixture / parametrize / hook）
- **Page Object模式** - 页面对象分层
- **SQLite** - 数据持久化
- **CSV数据驱动** - 参数化测试数据

## 测试覆盖

- 搜索功能
- 图书列表浏览
- 图书详情获取
- 评论查看
- 封面下载
- 分页遍历
- 数据持久化

## 学习路径

本项目展示了从基础到进阶的自动化测试学习过程：
1. 基础 Selenium 操作
2. Page Object 模式封装
3. Pytest 集成
4. 参数化与数据驱动
5. 数据库集成
