import sqlite3

import qrcode
from flask import Flask, request, render_template
from square import square

app = Flask(__name__)


def get_db():
    """データベースにつなぐ（共通部分を括り出した）"""
    con = sqlite3.connect('events.db')
    con.row_factory = sqlite3.Row
    return con


@app.route('/')
def index():
    return '<h1>Hello Flask!</h1><p><a href="/events">イベント一覧</a></p>'


@app.route('/hello')
def hello():
    name = request.args.get('name')
    return f'<h1>Hello, {name}</h1>'


@app.route('/square')
def square_page():
    x = int(request.args.get('x', 0))
    return f'<h1>{x} の2乗は {square(x)}</h1>'


@app.route('/events')
def events():
    with get_db() as con:
        rows = con.execute('SELECT * FROM events').fetchall()
    return render_template('events.html', events=rows)


@app.route('/qr')
def qr():
    # イベント一覧のURLをQRコードの画像にして static フォルダに保存する
    qrcode.make(request.host_url + 'events').save('static/qr.png')
    return '<img src="/static/qr.png">'
