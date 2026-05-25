import sqlite3
import threading

class DBHandler:
    #线程锁
    _instance_lock = threading.Lock()

    def __init__(self,db_path = 'data/books.db'):
        #连接数据库,参数 check_same_thread=False 允许跨线程访问
        self.conn = sqlite3.connect(db_path,check_same_thread=False)
        self.cursor = self.conn.cursor()
        #初始化创建表
        self._create_table()

    #创建表功能
    def _create_table(self):
        """
        创建 books 表，包含图书的基本信息
        - id 自增主键
        - title 书名，唯一，防止重复插入
        - author 作者名
        - rating 评分，浮点数
        - cover_url 封面图片地址
        """
        sql = '''
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT UNIQUE,
            author TEXT,
            rating REAL,
            cover_url TEXT
        );
        '''
        self.cursor.execute(sql)
        self.conn.commit()  # 提交事务，确保执行生效

    #插入图书信息
    def insert_book(self,title,author,rating,cover_url):
        """
                插入一本图书信息
                使用 try-except 捕获唯一约束冲突异常，避免重复插入导致程序崩溃
                """
        try:
            sql = 'INSERT INTO books (title, author, rating, cover_url) VALUES (?, ?, ?, ?)'
            self.cursor.execute(sql, (title, author, rating, cover_url))
            self.conn.commit()
        except sqlite3.IntegrityError:
            # 书名重复，数据库抛出唯一约束异常
            print(f'书籍《{title}》已存在，跳过插入。')

    #读取图书记录
    def query_all_books(self):
        """
        查询所有图书记录，返回一个列表，元素是元组形式的数据库行
        """
        sql = 'SELECT * FROM books'
        self.cursor.execute(sql)
        return self.cursor.fetchall()

    #批量导入
    def insert_books(self,books):
        sql= 'INSERT OR IGNORE INTO books (title, author, rating, cover_url) VALUES (?, ?, ?, ?)'
        self.cursor.executemany(sql, [(b['title'], b['author'], b['rating'], b['cover_url']) for b in books])
        self.conn.commit()


    #关闭数据库游标和连接
    def close(self):
        self.cursor.close()
        self.conn.close()
