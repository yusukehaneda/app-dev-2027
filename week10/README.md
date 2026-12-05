# 第10回　チームでの開発（教科書 第10章）

## 今日のゴール

- **pylint** でコードを採点し、コーディング規約（PEP 8）に合わせて直す
- 自分のアプリを **GitHub** に載せる（add → commit → push）
- 2人組で **コンフリクト** を起こして、解決する

開始時点のコード：[week09/finish](../week09/finish)

**GitHub のアカウントが必要です**（https://github.com で無料で作れます）。

## 演習（35分）

### 1. pylint で採点する（5分）

```
pip install pylint
pylint app.py
```

最後の `Your code has been rated at ○○/10` が点数です。指摘を **2つ以上** 直して、点数を上げよう。

よくある指摘：

| コード | 意味 | 直し方 |
|---|---|---|
| C0114 missing-module-docstring | ファイルの説明がない | 1行目に `"""イベント出欠アプリ"""` |
| C0116 missing-function-docstring | 関数の説明がない | `def` の次の行に `"""一覧を表示する"""` |
| W0311 bad-indentation | インデントがずれている | スペース4つに揃える |
| C0304 missing-final-newline | 最後に改行がない | ファイルの最後で Enter |

### 2. Git の準備（3分、最初の1回だけ）

```
git config --global user.name "GitHubのユーザー名"
git config --global user.email "GitHubのnoreplyアドレス"
```

> メールアドレスは公開されます。GitHub の「Settings → Emails」にある `○○@users.noreply.github.com` を使うと、本当のアドレスを隠せます。

### 3. .gitignore を作る（2分）

`appdev` フォルダに `.gitignore` というファイルを作る（先頭のドットを忘れずに）。**リポジトリに入れないもの** を書きます。

```
.venv/
__pycache__/
.pytest_cache/
*.db
events.json
static/qr.png
.env
```

仮想環境やデータベースは、各自のPCで作るものなので入れません。

### 4. GitHub に載せる（10分）

VS Code を使う方法（おすすめ）：

1. 左の「ソース管理」アイコン →「リポジトリを初期化する」
2. 変更されたファイルの一覧が出る。上の入力欄に「最初のコミット」と書いて「コミット」（「ステージする変更がありません」と聞かれたら「はい」）
3. 「Branch の発行」→ GitHub にサインイン →「Publish to GitHub public repository」
4. ブラウザで GitHub を開き、ファイルが載っていることを確かめる

コマンドを使う方法：

```
git init
git add .
git commit -m "最初のコミット"
```

GitHub で「New repository」から空のリポジトリ（`appdev`）を作り、表示されるコマンドを実行する。

```
git remote add origin https://github.com/ユーザー名/appdev.git
git branch -M main
git push -u origin main
```

### 5. 2人組でコンフリクト（13分）

Aさん（リポジトリの持ち主）と Bさん で行います。

1. A：GitHub のリポジトリの「Settings → Collaborators」で B を招待する。B はメールで承認
2. B：A のリポジトリを `git clone https://github.com/Aのユーザー名/appdev.git` して開く
3. **2人とも** `messages.py` の `'title': 'イベント一覧'` を **違う言葉** に変える
4. A が先に commit → push
5. B も commit → push → **拒否される**（`rejected`）
6. B：`git pull` → **コンフリクト**。ファイルにこんな印が入る：

```
<<<<<<< HEAD
    'ja': {'title': 'Bさんの言葉', ...
=======
    'ja': {'title': 'Aさんの言葉', ...
>>>>>>> ...
```

7. **2人で相談して** どちらを残すか決め、印を消して保存 → commit → push

終わったら役割を交代してもう1回。

### 6. 履歴を見る（2分）

```
git log --oneline
```

コミットメッセージを見て、何をしたか分かる？

## 提出（manaba）

- 自分の GitHub リポジトリの URL
- pylint の点数（直す前と後）
- 振り返り3行：コンフリクトをどう解決したか

## よくあるエラー

| 症状 | 原因と対処 |
|---|---|
| `Author identity unknown` | 手順2の `git config` をしていない |
| `rejected ... (fetch first)` | 他の人が先に push した。`git pull` してから push |
| `.venv` が GitHub に載ってしまった | `.gitignore` を作る前に add した。`git rm -r --cached .venv` → commit → push |
| push でパスワードを聞かれる | GitHub はパスワードでは push できない。VS Code の GitHub サインインを使う |
| **パスワードや秘密の鍵を push してしまった** | 消しても履歴に残る。すぐに教員に相談し、その鍵は使わないようにする |

完成コード：[finish/](finish)
