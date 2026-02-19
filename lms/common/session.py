import pymysql

class Session:
    @staticmethod
    def get_connection():
        return pymysql.connect(
            host='localhost',
            user='test02',
            password='1234',
            database='test02',
            charset='utf8mb4',
            cursorclass=pymysql.cursors.DictCursor
        )