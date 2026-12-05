import qrcode
from flask import Flask, abort, redirect, request, render_template, url_for

from db import get_db
from messages import MESSAGES
from square import square

app = Flask(__name__)


@app.route('/')
def index():
    return '<h1>Hello Flask!</h1><p><a href="/events">イベント一覧</a></p>'


@app.route('/hello')
def hello():
    name = request.args.get('name')
    return f'<h1>Hello, {name}</h1>'


@app.route('/square')
def square_page():
    try:
        x = int(request.args.get('x', 0))
    except ValueError:                       # 「はたち」などの数でない入力
        return '<p>x には整数を入れてください</p>', 400
    return f'<h1>{x} の2乗は {square(x)}</h1>'


def show_events(error=None):
    """イベント一覧の画面を作る（/events と /add で共通）"""
    lang = request.args.get('lang', 'ja')
    msg = MESSAGES.get(lang, MESSAGES['ja'])
    with get_db() as con:
        rows = con.execute('SELECT * FROM events').fetchall()
    return render_template('events.html', events=rows, msg=msg, error=error)


@app.route('/events')
def events():
    return show_events()


@app.route('/add', methods=['POST'])
def add():
    title = request.form.get('title', '').strip()
    date = request.form.get('date', '').strip()
    if not title:                                       # 入力チェック
        return show_events(error='タイトルを入力してください')
    with get_db() as con:
        con.execute('INSERT INTO events (title, date) VALUES (?, ?)', (title, date))
    return redirect(url_for('events'))


@app.route('/events/<int:event_id>')
def event_detail(event_id):
    with get_db() as con:
        row = con.execute('SELECT * FROM events WHERE id = ?', (event_id,)).fetchone()
    if row is None:
        abort(404)                                      # 見つかりません
    return render_template('event.html', event=row)


@app.errorhandler(404)
def not_found(e):
    return '<h1>ページが見つかりません</h1><p><a href="/events">イベント一覧へ</a></p>', 404


@app.route('/qr')
def qr():
    qrcode.make(request.host_url + 'events').save('static/qr.png')
    return '<img src="/static/qr.png">'
