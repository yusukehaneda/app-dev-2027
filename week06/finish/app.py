import qrcode
from flask import Flask, request, render_template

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
    x = int(request.args.get('x', 0))
    return f'<h1>{x} の2乗は {square(x)}</h1>'


@app.route('/events')
def events():
    lang = request.args.get('lang', 'ja')
    msg = MESSAGES.get(lang, MESSAGES['ja'])   # 知らない言語なら日本語
    with get_db() as con:
        rows = con.execute('SELECT * FROM events').fetchall()
    return render_template('events.html', events=rows, msg=msg)


@app.route('/qr')
def qr():
    qrcode.make(request.host_url + 'events').save('static/qr.png')
    return '<img src="/static/qr.png">'
