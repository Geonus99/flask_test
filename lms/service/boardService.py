from lms.common import Session
from lms.domain import Board


class BoardService:
    @staticmethod
    def list():
        conn = Session.get_connection()
        try:
            with conn.cursor() as cursor:
                sql = """
                SELECT b.*, m.name as writer_name
                FROM boards b
                JOIN members m ON b.member_id = m.id
                ORDER BY b.id DESC
                """
                cursor.execute(sql)
                rows = cursor.fetchall()
                boards = [Board.from_db(row) for row in rows]
                return boards
        finally:
            conn.close()

    @staticmethod
    def write(user_id, title, content):
        conn = Session.get_connection()
        try:
            with conn.cursor() as cursor:
                sql = "INSERT INTO boards (member_id, title, content) VALUES (%s, %s, %s)"
                cursor.execute(sql, (user_id, title, content))
                conn.commit()
                return True
        finally:
            conn.close()

    @staticmethod
    def view(board_id):
        conn = Session.get_connection()
        try:
            with conn.cursor() as cursor:
                sql = """
                SELECT b.*, m.name as writer_name, m.uid as writer_uid
                FROM boards b
                JOIN members m ON b.member_id = m.id
                WHERE b.id = %s
                """
                cursor.execute(sql, (board_id,))
                row = cursor.fetchone()
                return row
        finally:
            conn.close()

    @staticmethod
    def search(keyword):
        conn = Session.get_connection()
        try:
            with conn.cursor() as cursor:
                sql = """
                        SELECT b.*, m.name as writer_name
                        FROM boards b
                        JOIN members m ON b.member_id = m.id
                        where m.name LIKE %s
                        ORDER BY b.id DESC
                        """
                cursor.execute(sql, (f"%{keyword}%",))
                rows = cursor.fetchall()
                return rows
        finally:
            conn.close()
