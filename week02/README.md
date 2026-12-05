# 第2回　開発環境とツール（教科書 第2章）

## 今日のゴール

ブラウザに **Hello Flask!** と表示する。

前提：[事前課題](../setup/README.md) で Python と VS Code を入れてあること。

> Mac の人は、`py` を `python3` に読みかえてください。

## 演習（35分）

### 1. 作業用のフォルダを作る（3分）

1. ドキュメントなど分かりやすい場所に `appdev` というフォルダを作る。
   - **OneDrive の中や、日本語・空白を含むフォルダ名は避ける**（トラブルの元）
2. VS Code で「ファイル → フォルダーを開く」から `appdev` を開く。
3. 「ターミナル → 新しいターミナル」で、画面の下にターミナルを出す。

### 2. 仮想環境（venv）を作る（7分）

この授業専用の Python の環境を作ります（第5回で詳しく学びます）。

Windows：

```
py -m venv .venv
.venv\Scripts\activate
```

Mac：

```
python3 -m venv .venv
source .venv/bin/activate
```

行の先頭に **`(.venv)`** と表示されれば成功です。

> **これから毎回**、ターミナルを開いたら `activate` の行を実行してから作業します。

### 3. Flask を入れる（5分）

```
pip install flask
```

最後に `Successfully installed ... flask-3.x.x ...` と出れば OK。

### 4. app.py を書く（10分）

VS Code で新しいファイル `app.py` を作り、**自分で打ち込んで** ください（コピペはしない。Word や PDF からのコピペは特にダメ。第2回の講義の “ ” の話を思い出そう）。

```python
from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return '<h1>Hello Flask!</h1>'
```

### 5. 動かす（5分）

```
flask run
```

`Running on http://127.0.0.1:5000` と出たら、ブラウザで **http://127.0.0.1:5000** を開く。

- `WARNING: This is a development server.` は「開発用のサーバーです」という注意。今は気にしなくてよい。
- 止めるときは、ターミナルで **Ctrl + C**。

### 6. 変えてみる（5分）

`Hello Flask!` を自分の名前に変えて保存 → Ctrl + C で止めて、もう一度 `flask run` → ブラウザを再読み込み。

## 提出（manaba）

- ブラウザに表示した画面のスクリーンショット
- 振り返り3行：つまずいた所と、どう解決したか

## よくあるエラー

| 症状 | 原因と対処 |
|---|---|
| `.venv\Scripts\activate` で「スクリプトの実行が無効」 | PowerShell の制限。`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` を実行してから、もう一度 |
| `flask` が見つからない（`flask : 用語 'flask' は…`） | `(.venv)` が表示されていない。activate し忘れ |
| `Error: Could not locate a Flask application` | `app.py` と違うフォルダで実行している。`ls`（Windows は `dir`）で app.py があるか確認 |
| `SyntaxError: invalid character '“'` | クォートが全角や “ ” になっている。半角の `'` で打ち直す |
| `IndentationError` | `return` の行の先頭にスペース4つ |
| ブラウザで「接続できません」 | `flask run` が止まっている。ターミナルを確認 |

完成コード：[finish/app.py](finish/app.py)
