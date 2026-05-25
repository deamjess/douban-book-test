豆瓣图书自动化测试项目

基于 Python + Selenium + Pytest + Page Object 模式的豆瓣图书自动化测试框架。学自动化测试的时候拿豆瓣图书练的手，从最基础的元素定位开始，一步步加上 POM 封装、数据驱动、数据库持久化，算是把自动化测试的常见套路都走了一遍。

项目结构

plaintext
pom_douban_book/
├── conftest.py           # pytest 全局配置（driver fixture + 失败截图）
├── requirements.txt      # 依赖列表
├── base/
│   ├── base_page.py      # 基础页面类（查找/点击/输入/等待）
│   └── base_list_page.py # 列表页基类（翻页/获取书籍）
├── page/
│   ├── book_search_page.py   # 搜索页面
│   ├── book_list_page.py     # 图书列表页
│   └── book_detail_page.py   # 图书详情页
├── test/
│   ├── csv/                  # 测试数据
│   ├── test_search.py        # 搜索测试
│   ├── test_douban_book.py   # 点击进入详情
│   ├── test_book_detail.py   # 获取详细信息
│   ├── test_book_parametrized.py  # 参数化测试
│   ├── test_pagination.py    # 分页测试
│   ├── test_save_books_to_db.py   # 保存到数据库
│   ├── test_books_from_csv.py     # CSV数据驱动
│   ├── test_view_more_comments.py # 查看评论
│   └── ...                       # 更多测试用例
└── utils/
    ├── db_handler.py     # SQLite 数据库操作
    └── screenshot.py     # 截图工具


技术栈

Selenium - 浏览器自动化，核心驱动
Pytest - 测试框架，fixture / parametrize / hook 都用到了
Page Object 模式 - 页面对象分层，改页面不用改测试逻辑
SQLite - 数据持久化，抓下来的书库存本地库
CSV 数据驱动 - 参数化测试数据，批量跑不同搜索词

安装依赖

bash
pip install -r requirements.txt


运行测试

bash
# 跑全部用例
pytest

# 跑指定测试
pytest test/test_search.py -v

# 参数化测试
pytest test/test_book_parametrized.py -v


测试覆盖

搜索功能 —— 最先写的，验证基本流程能跑通
图书列表浏览
图书详情获取
评论查看
封面下载
分页遍历 —— 翻页这块踩过坑，动态加载等不到元素就报错
数据持久化 —— 后期加的，想把爬到的数据存下来做分析

设计思路

这个项目不是一开始就按完整架构写的，而是边学边加：

base 层：把 Selenium 的查找、点击、输入这些重复操作抽出来，写成 base_page。后来发现列表页有翻页、获取书籍这类公共逻辑，又抽了 base_list_page
page 层：每个页面对应一个类，元素定位和方法都放在里面，测试层只调方法不碰定位。这样豆瓣改版了只改 page 层就行
test 层：纯测试逻辑，用 pytest 的 fixture 管理 driver 生命周期，parametrize 做数据驱动
utils 层：数据库操作和截图工具单独放，不跟页面逻辑混

学习路径

本项目完整走了一遍自动化测试从入门到能用的过程：

基础 Selenium 操作 —— 先能跑起来，元素定位、点击、输入
Page Object 模式封装 —— 代码复用和维护性，不封装真的改不动
Pytest 集成 —— fixture 管理 driver，conftest 做全局配置
参数化与数据驱动 —— CSV 批量喂数据，一个用例覆盖多种场景
数据库集成 —— SQLite 存结果，从"跑测试"到"留数据"

注意事项

豆瓣页面结构可能会变，元素定位失效的话需要更新 page 层的定位器
频繁请求可能触发反爬，实际运行时注意加等待时间
Chrome Driver 版本要和本地浏览器版本匹配，不然启动就报错

写在最后

这个项目是学自动化测试时的练手作品，覆盖了 POM、数据驱动、持久化这些常见模式，适合拿来入门参考。代码不算完美，但该有的分层和规范都有，后面可以根据自己业务场景扩展。
