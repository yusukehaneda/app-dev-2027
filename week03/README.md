# 第3回　ユーザインタフェース（教科書 第3章）

## 今日のゴール

同じ「2乗する」処理を、**関数（レベル0）→ CLI（レベル1）→ Web（レベル4）** の3つのインタフェースで動かす。最後にテンプレートでイベント一覧を表示する。

開始時点のコード：[week02/finish](../week02/finish)（前回の `appdev` フォルダをそのまま使う）

## 準備

```
.venv\Scripts\activate        （Mac: source .venv/bin/activate）
```

## 演習（28分）

### 1. レベル0：関数（5分）

`square.py` を作る。

```python
def square(x):
    y = x * x      # Process
    return y       # Output


# このファイルを直接実行したときだけ動く（import されたときは動かない）
if __name__ == '__main__':
    print(square(5))   # 引数 5 が Input
```

```
py square.py
```

`25` と出れば OK。

> `if __name__ == '__main__':` は、スライドにはなかった行です。これがないと、他のファイルから `import` したときにも `25` が表示されてしまいます。

### 2. レベル1：CLI（5分）

`cli.py` を作る。

```python
from square import square


def cli():
    x = int(input('x = '))   # Input（キーボード）
    y = square(x)            # Process（レベル0の関数を利用）
    print(f'y = {y}')        # Output（画面）


cli()
```

```
py cli.py
```

数を入れて Enter。**同じ square 関数** を使っていることを確認。

### 3. レベル4：Web（8分）

`app.py` を次のように書きかえる（前回の Hello Flask! に足していく）。

```python
from flask import Flask, request, render_template
from square import square

app = Flask(__name__)


@app.route('/')
def index():
    return '<h1>Hello Flask!</h1><p><a href="/events">イベント一覧</a></p>'


# 教科書 図3.14：/hello?name=Jun
@app.route('/hello')
def hello():
    name = request.args.get('name')   # Input
    return f'<h1>Hello, {name}</h1>'  # Output


# 同じ square 関数を Web で使う：/square?x=5
@app.route('/square')
def square_page():
    x = int(request.args.get('x', 0))
    return f'<h1>{x} の2乗は {square(x)}</h1>'
```

`flask run` して、ブラウザで次を開く：

- http://127.0.0.1:5000/hello?name=自分の名前
- http://127.0.0.1:5000/square?x=5

> `request.args.get('x')` で受け取った値は **文字** なので、`int()` で数にしています。

### 4. イベント出欠アプリの第一歩：テンプレート（10分）

`app.py` の `app = Flask(__name__)` の下に、イベントのデータを足す：

```python
EVENTS = [
    {'title': 'ゼミ合宿の説明会', 'date': '12/10'},
    {'title': 'サークル新歓ミーティング', 'date': '12/15'},
]
```

ファイルの最後に、ルートを足す：

```python
@app.route('/events')
def events():
    return render_template('events.html', events=EVENTS)
```

`templates` フォルダを作り、その中に `events.html` を作る（**フォルダ名は templates で決まり**）。

```html
<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <title>イベント一覧</title>
</head>
<body>
  <h1>イベント一覧</h1>
  <ul>
  {% for e in events %}
    <li>{{ e.date }}　{{ e.title }}</li>
  {% endfor %}
  </ul>
</body>
</html>
```

http://127.0.0.1:5000/events を開く。`EVENTS` にイベントを1つ足して、再起動して確かめよう。

### 早く終わった人

- `/square?x=はたち` を開くとどうなる？（第9回の予習）
- `/hello?name=<b>太字</b>` を開くとどうなる？（第12回の予習）

## 提出（manaba）

- `/square?x=5` と `/events` の画面のスクリーンショット
- 振り返り3行：3つのレベルで「同じところ」と「違うところ」

## よくあるエラー

| 症状 | 原因と対処 |
|---|---|
| `ModuleNotFoundError: No module named 'square'` | `square.py` が `app.py` と同じフォルダにない |
| `jinja2.exceptions.TemplateNotFound: events.html` | `templates` フォルダの名前や場所が違う（`template` になっていない？） |
| `/square` で `ValueError` | `x` に数でないものが入った。今回はそれで正常（第9回で直す） |
| 変更が反映されない | Ctrl + C で止めて、もう一度 `flask run`（`flask run --debug` なら自動で再起動） |

完成コード：[finish/](finish)
