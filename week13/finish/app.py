"""イベント出欠アプリ（第13回：更新・削除・ログイン）"""
import os

import qrcode
from flask import (Flask, abort, g, redirect, render_template, request,
                   session, url_for)

from auth import check_login, load_user, login_required, register_user
from db import get_db
from messages import MESSAGES

app = Flask(__name__)
# セッションに使う秘密の鍵。本番では環境変数で渡し、GitHub には書かない
app.secret_key = os.environ.get('SECRET_KEY', 'dev-only-secret')

# サーバーでリバースプロキシ（Caddy）の後ろで動かすとき、元の URL（https など）を正しく知るため
if os.environ.get('BEHIND_PROXY') == '1':
    from werkzeug.middleware.proxy_fix import ProxyFix  # pylint: disable=import-outside-toplevel
    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)

STATUSES = ('yes', 'no', 'maybe')

app.before_request(load_user)   # 毎回のリクエストの前に、ログイン中の利用者を調べる


@app.context_processor
def inject_messages():
    """どのテンプレートでも msg（今の言語の文言）を使えるようにする"""
    lang = request.args.get('lang')
    if lang in MESSAGES:
        session['lang'] = lang
    return {'msg': MESSAGES[session.get('lang', 'ja')]}


# ---------- ログイン（認証） ----------

@app.route('/register', methods=['GET', 'POST'])
def register():
    """利用者の登録"""
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        error = register_user(username, password)
        if error:
            return render_template('register.html', error=error, username=username)
        return redirect(url_for('login'))
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    """ログイン"""
    if request.method == 'POST':
        user_id = check_login(request.form.get('username', '').strip(),
                              request.form.get('password', ''))
        if user_id is None:
            # どちらが違うかは教えない（攻撃のヒントになるため）
            return render_template('login.html', error='名前かパスワードが違います')
        lang = session.get('lang')
        session.clear()                      # ログインのたびにセッションを作り直す
        session['user_id'] = user_id
        if lang:
            session['lang'] = lang
        next_url = request.args.get('next', '')
        if not next_url.startswith('/') or next_url.startswith('//'):
            next_url = url_for('events')     # 外のサイトへは移動させない
        return redirect(next_url)
    return render_template('login.html')


@app.route('/logout', methods=['POST'])
def logout():
    """ログアウト"""
    session.pop('user_id', None)
    return redirect(url_for('events'))


# ---------- イベント（CRUD） ----------

@app.route('/')
def index():
    """トップは一覧へ"""
    return redirect(url_for('events'))


@app.route('/events')
def events():
    """イベント一覧（Read）"""
    with get_db() as con:
        rows = con.execute('SELECT * FROM events ORDER BY date').fetchall()
    return render_template('events.html', events=rows)


def check_event_form():
    """フォームの値を取り出してチェックする。(title, date, error) を返す"""
    title = request.form.get('title', '').strip()
    date = request.form.get('date', '').strip()
    error = None
    if not title:
        error = 'タイトルを入力してください'
    elif len(title) > 100:
        error = 'タイトルは100文字以内にしてください'
    return title, date, error


@app.route('/events/new', methods=['GET', 'POST'])
@login_required
def new_event():
    """イベントの登録（Create）。ログインした人だけ"""
    if request.method == 'POST':
        title, date, error = check_event_form()
        if error:
            return render_template('new.html', error=error, title=title, date=date)
        with get_db() as con:
            con.execute('INSERT INTO events (title, date, owner_id) VALUES (?, ?, ?)',
                        (title, date, g.user['id']))
        return redirect(url_for('events'))
    return render_template('new.html')


def find_event(event_id):
    """イベントを1件取り出す。なければ 404"""
    with get_db() as con:
        row = con.execute('SELECT * FROM events WHERE id = ?', (event_id,)).fetchone()
    if row is None:
        abort(404)
    return row


def find_own_event(event_id):
    """自分が登録したイベントを取り出す。他の人のものなら 403（禁止）"""
    event = find_event(event_id)
    if event['owner_id'] != g.user['id']:
        abort(403)
    return event


@app.route('/events/<int:event_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_event(event_id):
    """イベントの更新（Update）。登録した本人だけ"""
    event = find_own_event(event_id)
    if request.method == 'POST':
        title, date, error = check_event_form()
        if error:
            return render_template('edit.html', event=event, error=error)
        with get_db() as con:
            con.execute('UPDATE events SET title = ?, date = ? WHERE id = ?',
                        (title, date, event_id))
        return redirect(url_for('event_detail', event_id=event_id))
    return render_template('edit.html', event=event)


@app.route('/events/<int:event_id>/delete', methods=['POST'])
@login_required
def delete_event(event_id):
    """イベントの削除（Delete）。登録した本人だけ。データを変えるので POST"""
    find_own_event(event_id)
    with get_db() as con:
        con.execute('DELETE FROM answers WHERE event_id = ?', (event_id,))
        con.execute('DELETE FROM events WHERE id = ?', (event_id,))
    return redirect(url_for('events'))


@app.route('/events/<int:event_id>')
def event_detail(event_id):
    """イベントの詳細と、出欠の回答の一覧"""
    event = find_event(event_id)
    with get_db() as con:
        answers = con.execute('SELECT * FROM answers WHERE event_id = ? ORDER BY id',
                              (event_id,)).fetchall()
    counts = {s: sum(1 for a in answers if a['status'] == s) for s in STATUSES}
    is_owner = g.user is not None and event['owner_id'] == g.user['id']
    return render_template('event.html', event=event, answers=answers, counts=counts,
                           statuses=STATUSES, is_owner=is_owner,
                           error=request.args.get('error'))


@app.route('/events/<int:event_id>/answer', methods=['POST'])
def answer(event_id):
    """出欠を回答する（ログインなしでも回答できる）"""
    find_event(event_id)
    name = request.form.get('name', '').strip()
    status = request.form.get('status', '')
    if not name or status not in STATUSES:
        return redirect(url_for('event_detail', event_id=event_id,
                                error='名前と出欠を入力してください'))
    with get_db() as con:
        con.execute('INSERT INTO answers (event_id, name, status) VALUES (?, ?, ?)',
                    (event_id, name, status))
    return redirect(url_for('event_detail', event_id=event_id))


@app.route('/qr')
def qr():
    """イベント一覧のURLをQRコードにする"""
    os.makedirs('static', exist_ok=True)
    qrcode.make(url_for('events', _external=True)).save('static/qr.png')
    return render_template('qr.html')


@app.errorhandler(403)
def forbidden(_error):
    """403（禁止）のページ"""
    return render_template('error.html',
                           message='このイベントを変更できるのは、登録した人だけです'), 403


@app.errorhandler(404)
def not_found(_error):
    """404（見つかりません）のページ"""
    return render_template('error.html', message='ページが見つかりません（404）'), 404
