from _pyrepl.commands import delete

from flask import Flask, render_template, request, redirect, url_for, session
from lms.service import MemberService, BoardService, boardService

app = Flask(__name__)
app.secret_key = 'test02'

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')

    uid = request.form.get('uid')
    password = request.form.get('upw')

    user = MemberService.login(uid, password)
    if user:
        session['user_id'] = user['id']
        session['user_uid'] = user['uid']
        session['user_name'] = user['name']
        session['user_role'] = user['role']
        return redirect(url_for('index'))

    return "<script>alert('아이디 또는 비밀번호가 틀렸습니다.'); history.back();</script>"

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/join', methods=['GET','POST'])
def join():
    if request.method == 'GET':
        return render_template('join.html')

    uid = request.form.get('uid')
    password = request.form.get('upw')
    name = request.form.get('name')
    user = MemberService.sign(uid, password, name)
    if user:
        return "<script>alert('회원가입이 완료되었습니다.');location.href='/login';</script>"

    return "<script>alert('이미 존재하는 아이디입니다.'); history.back();</script>"

@app.route('/mypage')
def mypage():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    user_info, board_count = MemberService.mypage(session)
    return render_template('mypage.html', user=user_info, board_count=board_count)

@app.route('/member/edit', methods=['GET','POST'])
def mypage_edit():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    if request.method == 'GET':
        return render_template('member_edit.html', user=session)

    new_name = request.form.get('name')
    new_password = request.form.get('password')
    user_id = session.get('user_id')

    user_edit = MemberService.edit(user_id, new_name, new_password)
    if user_edit:
        session['user_id'] = user_id
        return "<script>alert('정보가 수정되었습니다.'); location.href='/mypage';</script>"
    return "<script>alert('수정 취소.'); history.back();</script>"

@app.route('/board')
def board():
    keyword = request.args.get('keyword')

    if keyword:
        boards = BoardService.search(keyword)
    else:
        boards = BoardService.list()
    return render_template('board_list.html',boards=boards)

@app.route('/board/write', methods=['GET','POST'])
def board_write():
    if 'user_id' not in session:
        return "<script>alert('로그인 후 이용 가능합니다.');location.href='/login';</script>"

    if request.method == 'GET':
        return render_template('board_write.html')

    title = request.form.get('title')
    content = request.form.get('content')
    user_id = session.get('user_id')

    bd_write = BoardService.write(user_id, title, content)
    if bd_write:
        return redirect(url_for('board'))
    return "<script>alert('글 쓰기 취소.'); history.back();</script>"

@app.route("/board/view/<int:board_id>")
def board_view(board_id):
    bd_view = BoardService.view(board_id)
    return render_template('board_view.html', board=bd_view)

@app.route('/')
def index():
    return render_template('main.html')
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)