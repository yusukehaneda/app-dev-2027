# 発展課題：自分のアプリをインターネットに公開する

> ## これは必須ではありません
>
> **やらなくても、成績が下がることは一切ありません。** 授業の課題は、自分のPCで `flask run` して動けば十分です。
>
> 興味がある人、余裕がある人だけ挑戦してください。**実施した人は、最終課題の評価で加点の対象** にします（提出のしかたは最後を見てください）。

## どんな課題？

第13回で先生がデモしたように、自分のアプリを **インターネットに公開** して、スマホや友だちのPCから使えるようにします。

ここでは、無料で Flask と SQLite が使える **PythonAnywhere**（https://www.pythonanywhere.com/）を使います。

| | 自分のPC（いつもの授業） | PythonAnywhere（この課題） |
|---|---|---|
| URL | http://127.0.0.1:5000 （自分だけ） | https://ユーザー名.pythonanywhere.com （誰でも） |
| 起動 | `flask run` | PythonAnywhere が動かしてくれる |
| 通信 | HTTP | **HTTPS**（暗号化） |
| データ | 自分のPCの `events.db` | PythonAnywhere の中の `events.db` |

前提：

- 第10回で、自分のアプリを **GitHub に push してある**
- アプリのフォルダに `requirements.txt` と `init_db.py` がある（第5回・第4回）

時間の目安：1〜2時間。

---

## 公開する前に必ず確認すること（安全のため）

公開すると、**URL を知っている人なら誰でも** アクセスできます。

- [ ] **本名、学籍番号、メールアドレス、住所など、個人の情報を入れない**（テスト用のデータだけにする）
- [ ] パスワードや秘密の鍵（`SECRET_KEY`）を **GitHub に書いていない**（第10回）
- [ ] 画面に表示する値が **エスケープ** されている（`{{ }}` を使っている。第12回）
- [ ] SQL の値を **`?`（プレースホルダ）** で渡している（第12回）
- [ ] できれば **ログイン** を付けて、本人だけがデータを変えられるようにする（第13回）
- [ ] `flask run --debug` の **デバッグモードは使わない**（第8回。この手順ではそもそも使いません）

---

## 手順

### 1. アカウントを作る（5分）

1. https://www.pythonanywhere.com/ を開き、「Pricing & signup」→ **「Create a Beginner account」**（無料）
2. ユーザー名、メールアドレス、パスワードを入れる（クレジットカードは不要）
3. 届いたメールで、メールアドレスを確認する

> **ユーザー名は URL になります**（`ユーザー名.pythonanywhere.com`）。本名ではなく、ニックネームにしよう。

### 2. GitHub からコードを持ってくる（5分）

PythonAnywhere の「Consoles」→「**Bash**」を開き、次を入力する（`あなた` と `appdev` は自分のものに変える）。

```
git clone https://github.com/あなた/appdev.git
cd appdev
ls
```

`app.py` などが表示されれば OK。

### 3. 仮想環境とライブラリ（10分）

まず「**Web**」タブを開き、「Add a new web app」の画面で **選べる Python のバージョン**（例：3.13）を確かめておく。同じバージョンで仮想環境を作る（例は 3.13 の場合）。

```
python3.13 -m venv ~/appdev/.venv
source ~/appdev/.venv/bin/activate
pip install -r requirements.txt
python init_db.py
```

`events.db を作りました` と出れば OK。

### 4. Web アプリを作る（10分）

「**Web**」タブ →「**Add a new web app**」

1. 「Next」
2. **「Manual configuration」** を選ぶ（「Flask」ではない。自分のコードを使うため）
3. 手順3と同じ Python のバージョンを選ぶ →「Next」

できた設定画面で、次の2つを書く。

| 項目 | 書く値 |
|---|---|
| Source code | `/home/ユーザー名/appdev` |
| Virtualenv | `/home/ユーザー名/appdev/.venv` |

### 5. WSGI ファイルを書く（10分）

同じ画面の「Code」の欄にある **WSGI configuration file**（`/var/www/ユーザー名_pythonanywhere_com_wsgi.py`）をクリックして開く。

**中身を全部消して**、次に置きかえる（`ユーザー名` を自分のものに）。

```python
import os
import sys

path = '/home/ユーザー名/appdev'
if path not in sys.path:
    sys.path.insert(0, path)
os.chdir(path)    # events.db を、アプリのフォルダで探すため

# セッションの秘密の鍵（このファイルは GitHub には上がらない）
# 下の値は、Bash で python3 -c "import secrets; print(secrets.token_hex(32))" を実行して作った値に変える
os.environ['SECRET_KEY'] = 'ここに長いランダムな文字列'

from app import app as application
```

「Save」を押す。

> **WSGI**：本番用のサーバーが Python の Web アプリを呼び出すときの決まりごとです。第13回のデモの gunicorn も同じ決まりを使っています。
>
> 秘密の鍵は、アプリの `app.py` が `os.environ.get('SECRET_KEY', ...)` で読むようにしておく（第12回の見本と同じ）。

### 6. 起動して確かめる（5分）

「Web」タブの上にある緑の **「Reload」** を押し、`https://ユーザー名.pythonanywhere.com/events` を開く。

スマホでも開いてみよう。QR コード（第5回の `/qr`）を使ってもよい。

### 7. コードを直したら

1. 自分のPCで直して `git push`
2. PythonAnywhere の Bash で：

```
cd ~/appdev
git pull
```

3. 「Web」タブの **「Reload」**

ライブラリを足したときは、Bash で `source ~/appdev/.venv/bin/activate` → `pip install -r requirements.txt` もする。

---

## うまくいかないとき

「Web」タブの下にある **Error log** を開いて、**一番下の行** を読む（第8回）。

| 症状 | 原因と対処 |
|---|---|
| 「Something went wrong」と表示される | Error log を読む。多くは WSGI ファイルのユーザー名やフォルダ名の間違い |
| `ModuleNotFoundError: No module named 'flask'` | Virtualenv の欄が空か、場所が違う。または仮想環境で `pip install` していない |
| `no such table: events` | `python init_db.py` を `~/appdev` の中で実行していない。WSGI ファイルの `os.chdir(path)` を忘れている |
| 直したのに変わらない | 「Reload」を押していない |
| 画像（QR コード）が出ない | 「Web」タブの「Static files」に URL `/static/` → Directory `/home/ユーザー名/appdev/static` を追加して Reload |
| 外のサイトの API につながらない | 無料のアカウントは、外へのアクセスが許可されたサイトだけに制限されている |

---

## 無料プランの注意

- 無料の Web アプリには **期限** があり、定期的に「Web」タブで延長のボタンを押す必要があります（期限は「Web」タブに表示されます）。
- 1日に使える CPU の時間に上限があります。授業のアプリなら、ふつうは足ります。
- 長く使わないとアカウントの中身が消されることがあります。**コードは GitHub にある** ので大丈夫ですが、データ（`events.db`）が必要なら、ダウンロードしておく。
- 授業が終わって使わなくなったら、「Web」タブの一番下の「Delete」で消しておこう。

> **ほかのサービスについて**：Render などの無料プランは、しばらくアクセスがないと止まり、そのときに **ファイル（SQLite のデータ）が消えます**。SQLite を使うこの授業のアプリには、PythonAnywhere の方が向いています。

---

## 提出（加点の対象）

最終提出（第14回）のときに、manaba の最終課題の欄に次を **追加で** 書いてください。

1. 公開した URL（`https://ユーザー名.pythonanywhere.com/...`）
2. スマホで開いた画面のスクリーンショット
3. 振り返り2〜3行：自分のPCで動かすのと、公開するのとで、何が違ったか（教科書の言葉を1つ使う。例：本番環境、HTTPS、依存関係、環境変数）

**繰り返しますが、この課題は必須ではありません。** 公開しなくても、最終課題は満点をとれます。
