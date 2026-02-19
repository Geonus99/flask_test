from lms.common.session import Session
class MemberService:

    @staticmethod
    def login(uid, password):
        conn = Session.get_connection()
        try:
            with conn.cursor() as cursor:
                sql = "select * from members where uid = %s and password = %s"
                cursor.execute(sql, (uid, password))
                return cursor.fetchone()
        finally:
            conn.close()

    @staticmethod
    def sign(uid, password, name):
        conn = Session.get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute("select * from members where uid = %s", (uid,))
                if cursor.fetchone():
                    return False

                sql = "insert into members(uid, password, name) values (%s, %s, %s)"
                cursor.execute(sql, (uid, password, name))
                conn.commit()
                return True
        finally:
            conn.close()

    @staticmethod
    def mypage(session):
        conn = Session.get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute("select * from members where id = %s", (session['user_id'],))
                user_info = cursor.fetchone()
                cursor.execute("SELECT count(*) as board_count FROM boards WHERE member_id = %s", (session['user_id'],))
                board_count = cursor.fetchone()['board_count']
                return user_info, board_count
        finally:
            conn.close()

    @staticmethod
    def edit(user_id, new_name, new_password):
        conn = Session.get_connection()
        try:
            with conn.cursor() as cursor:
                if new_password:  # 비밀번호 입력 시에만 변경
                    sql = "UPDATE members SET name =%s, password = %s WHERE id = %s"
                    cursor.execute(sql, (new_name, new_password, user_id))
                else:  # 이름만 변경
                    sql = "UPDATE members SET name = %s WHERE id = %s"
                    cursor.execute(sql, (new_name, user_id))
                conn.commit()
                return True

        finally:
            conn.close()
