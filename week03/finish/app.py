from flask import Flask, request, render_template
from square import square

app = Flask(__name__)

EVENTS = [
    {'title': 'ゼミ合宿の説明会', 'date': '12/10'},
    {'title': 'サークル新歓ミーティング', 'date': '12/15'},
]


@app.route('/')
def index():
    return '<h1>Hello Flask!</h1><p><a href="/events">イベント一覧</a></p>'


# 教科書 図3.14：/hello?name=Jun
@app.route('/hello')
def hello():
    name = request.args.get('name')   # Input
    return f'<h1>Hello, {name}</h1>'  # Output


# レベル4：同じ square 関数を Web で使う。/square?x=5
@app.route('/square')
def square_page():
    x = int(request.args.get('x', 0))
    return f'<h1>{x} の2乗は {square(x)}</h1>'


@app.route('/events')
def events():
    return render_template('events.html', events=EVENTS)
