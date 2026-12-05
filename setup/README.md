# 事前課題：開発環境の準備（第2回の授業までに）

第2回の授業では、自分のPCで Web アプリを動かします。授業の時間を演習に使えるように、**次の3つを授業の前に入れておいてください**。30分くらいかかります。

| 入れるもの | 何に使う？ |
|---|---|
| Python 3.13 | プログラムを動かす |
| Visual Studio Code（VS Code） | プログラムを書く（エディタ） |
| Git | 第10回から、GitHub にコードを送るのに使う |

うまくいかなくても大丈夫です。どこまでできたか、どんなエラーが出たかを第1回のアンケートに書いてください。

---

## Windows の人

### 1. Python

1. https://www.python.org/downloads/ を開き、「Download Python 3.13.x」をクリックする。
2. ダウンロードしたファイルを実行する。
3. **最初の画面の下にある「Add python.exe to PATH」に必ずチェックを入れる**。
4. 「Install Now」をクリックする。

確かめる：スタートメニューから「ターミナル」（または PowerShell）を開き、次を入力して Enter。

```
py --version
```

`Python 3.13.x` と出れば OK。

> **注意**：`python` と打つと Microsoft Store が開くことがあります。これは Windows の「アプリ実行エイリアス」のせいです。授業では `py` を使えば問題ありません。気になる人は「設定 → アプリ → アプリの詳細設定 → アプリ実行エイリアス」で python.exe と python3.exe をオフにしてください。

### 2. VS Code

1. https://code.visualstudio.com/ から「Download for Windows」。
2. インストールの途中の「PATH への追加」には、チェックを入れたままにする。
3. VS Code を開き、左の拡張機能のアイコン（四角が4つ）から **「Python」**（Microsoft 製）と **「Japanese Language Pack」** を入れる。

### 3. Git

1. https://git-scm.com/downloads から Windows 版をダウンロードして実行する。
2. 途中の質問は、すべて最初から選ばれているままで「Next」でよい。

確かめる：ターミナルを **開き直して** `git --version`

---

## Mac の人

### 1. Python

1. https://www.python.org/downloads/ から「Download Python 3.13.x」をダウンロードしてインストールする。
2. 「ターミナル」を開いて確かめる：

```
python3 --version
```

> Mac では `python` ではなく **`python3`** を使います。手順書の `py` は `python3` に読みかえてください。

### 2. VS Code

https://code.visualstudio.com/ からダウンロードし、「アプリケーション」フォルダに移す。拡張機能「Python」と「Japanese Language Pack」を入れる。

### 3. Git

ターミナルで `git --version` と打つ。入っていなければ「コマンドライン・デベロッパ・ツール」をインストールするか聞かれるので「インストール」を押す。

---

## どうしても自分のPCで動かないとき

ブラウザだけで使える **GitHub Codespaces** でも演習できます（GitHub のアカウントが必要。無料の範囲で足ります）。第2回の授業で説明します。

## よくあるエラー

| 症状 | 対処 |
|---|---|
| `py` も `python` も見つからない | Python のインストールで「Add python.exe to PATH」にチェックを入れ忘れた。インストーラーをもう一度実行し「Modify」→ PATH を追加。**ターミナルを開き直す** |
| インストールしたのにコマンドが見つからない | ターミナル（VS Code ならVS Code ごと）を開き直す |
| 英語のメッセージが出て止まった | 読み飛ばさずに、機械翻訳にかけて読む。スクリーンショットを撮っておく |
