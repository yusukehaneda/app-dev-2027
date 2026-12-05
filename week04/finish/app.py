import sqlite3

from flask import Flask, request, render_template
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
    # プログラムの中の EVENTS ではなく、データベースから取り出す
    with sqlite3.connect('events.db') as con:
        con.row_factory = sqlite3.Row
        rows = con.execute('SELECT * FROM events').fetchall()
    return render_template('events.html', events=rows)
