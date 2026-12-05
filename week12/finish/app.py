"""イベント出欠アプリ（第12回：登録・一覧・出欠の回答）"""
import os

import qrcode
from flask import (Flask, abort, redirect, render_template, request,
                   session, url_for)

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


@app.context_processor
def inject_messages():
    """どのテンプレートでも msg（今の言語の文言）を使えるようにする"""
    lang = request.args.get('lang')
    if lang in MESSAGES:
        session['lang'] = lang            # 選んだ言語をセッションに覚える
    return {'msg': MESSAGES[session.get('lang', 'ja')]}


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


@app.route('/events/new', methods=['GET', 'POST'])
def new_event():
    """イベントの登録（Create）。GET で画面、POST で登録"""
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        date = request.form.get('date', '').strip()
        if not title:
            return render_template('new.html', error='タイトルを入力してください',
                                   title=title, date=date)
        if len(title) > 100:
            return render_template('new.html', error='タイトルは100文字以内にしてください',
                                   title=title, date=date)
        with get_db() as con:
            con.execute('INSERT INTO events (title, date) VALUES (?, ?)', (title, date))
        return redirect(url_for('events'))      # 再読み込みで二重登録しないように
    return render_template('new.html')


def find_event(event_id):
    """イベントを1件取り出す。なければ 404"""
    with get_db() as con:
        row = con.execute('SELECT * FROM events WHERE id = ?', (event_id,)).fetchone()
    if row is None:
        abort(404)
    return row


@app.route('/events/<int:event_id>')
def event_detail(event_id):
    """イベントの詳細と、出欠の回答の一覧"""
    event = find_event(event_id)
    with get_db() as con:
        answers = con.execute('SELECT * FROM answers WHERE event_id = ? ORDER BY id',
                              (event_id,)).fetchall()
    counts = {s: sum(1 for a in answers if a['status'] == s) for s in STATUSES}
    return render_template('event.html', event=event, answers=answers, counts=counts,
                           statuses=STATUSES, error=request.args.get('error'))


@app.route('/events/<int:event_id>/answer', methods=['POST'])
def answer(event_id):
    """出欠を回答する"""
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


@app.errorhandler(404)
def not_found(_error):
    """404（見つかりません）のページ"""
    return render_template('404.html'), 404
