"""イベント出欠アプリ（第10回：コーディング規約に合わせて整えた版）"""
import qrcode
from flask import Flask, abort, redirect, request, render_template, url_for

from db import get_db
from messages import MESSAGES
from square import square

app = Flask(__name__)


@app.route('/')
def index():
    """トップページ"""
    return '<h1>Hello Flask!</h1><p><a href="/events">イベント一覧</a></p>'


@app.route('/hello')
def hello():
    """教科書 図3.14：/hello?name=Jun"""
    name = request.args.get('name')
    return f'<h1>Hello, {name}</h1>'


@app.route('/square')
def square_page():
    """/square?x=5 で2乗を表示する"""
    try:
        x = int(request.args.get('x', 0))
    except ValueError:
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
    """イベント一覧"""
    return show_events()


@app.route('/add', methods=['POST'])
def add():
    """イベントを追加する"""
    title = request.form.get('title', '').strip()
    date = request.form.get('date', '').strip()
    if not title:
        return show_events(error='タイトルを入力してください')
    with get_db() as con:
        con.execute('INSERT INTO events (title, date) VALUES (?, ?)', (title, date))
    return redirect(url_for('events'))


@app.route('/events/<int:event_id>')
def event_detail(event_id):
    """イベントの詳細"""
    with get_db() as con:
        row = con.execute('SELECT * FROM events WHERE id = ?', (event_id,)).fetchone()
    if row is None:
        abort(404)
    return render_template('event.html', event=row)


@app.errorhandler(404)
def not_found(_error):
    """404（見つかりません）のページ"""
    return '<h1>ページが見つかりません</h1><p><a href="/events">イベント一覧へ</a></p>', 404


@app.route('/qr')
def qr():
    """イベント一覧のURLをQRコードにする"""
    qrcode.make(request.host_url + 'events').save('static/qr.png')
    return '<img src="/static/qr.png">'
