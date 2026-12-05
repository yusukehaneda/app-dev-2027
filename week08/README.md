# 第8回　デバッグと最適化（教科書 第8章）

## 今日のゴール

- **バグハント**：バグが5つ入ったイベント出欠アプリを直す
- エラーメッセージ、デバッグプリント、デバッガ、ブラウザの開発者ツールを使い分ける
- プロファイラで遅い所を見つけ、メモ化で速くする

## 準備（3分）

[bughunt](bughunt) フォルダのファイルを、新しいフォルダ（例：`appdev-bughunt`）にコピーする。仮想環境は今までのものを使ってよい。

```
cd appdev-bughunt
..\appdev\.venv\Scripts\activate     （フォルダの場所に合わせる。Mac: source ../appdev/.venv/bin/activate）
py init_db.py
flask run --debug
```

`--debug` を付けると、エラーの画面が詳しくなり、保存すると自動で再起動します（**自分のPCの中だけで使う**）。

## 演習：バグハント（20分）

バグは5つあります。易しい順に並んでいます。

| # | 症状 | ヒント |
|---|---|---|
| 1 | アプリが起動しない | ターミナルのエラーの **一番下の行** と行番号 |
| 2 | `/events` を開くとエラー | エラー画面の一番下。何という名前が「ない」と言っている？ |
| 3 | 「Français」をクリックするとエラー | `KeyError` は辞書に「そのキーがない」 |
| 4 | 一覧の日付は出るのに、タイトルが出ない | テンプレートのつづり。エラーは出ない |
| 5 | `/square?x=3` の答えがおかしい（`/square?x=2` は正しい） | エラーは出ない。デバッグプリントかデバッガで中を見る |

直したら、次の表を manaba に提出します。

| # | どこを | どう直した | 何を使って見つけた（エラーメッセージ／print／デバッガ／F12） |
|---|---|---|---|

### 道具の使い方

**デバッグプリント**：怪しい所に `print(変数, file=sys.stderr)` を足す（`import sys` が必要）。終わったら消す。

**VS Code のデバッガ**：

1. 止めたい行の **行番号の左** をクリック → 赤い点（ブレークポイント）
2. 左の「実行とデバッグ」→「Python デバッガー」→「Flask」
3. ブラウザでアクセスすると、その行で止まる。左の「変数」で中身が見える
4. F10 で1行ずつ進む、F5 で続ける

**ブラウザの開発者ツール**：F12（Mac は Cmd + Option + I）。「要素」タブでHTMLを見る。

## 演習：プロファイラと最適化（7分）

[fib.py](fib.py) と [fibm.py](fibm.py) を `appdev-bughunt` にコピーして実行する。

```
python -m cProfile fib.py 30
python -m cProfile fibm.py 30
```

`function calls` の数と時間を比べよう。`fib.py 35` も試す（待たされる）。

考えよう：`python fibm.py 100` はエラーになる。なぜ？

## デバッグプリントの練習（教科書 8.2.1）

[triangle.py](triangle.py)：偶数段を飛ばして三角形を描きたいのにエラーになる。

```
py triangle.py
py triangle.py > nul         （Windows：本来の出力を捨てて、デバッグプリントだけ見る）
python3 triangle.py > /dev/null   （Mac）
```

[crash.py](crash.py)：`python -m pdb crash.py` でデバッガを使う練習（使い方はファイルの先頭に書いてあります）。

## 提出（manaba）

- バグハントの表（5つの場所、直し方、見つけた手法）
- 振り返り3行：一番役に立ったデバッグの方法

## よくあるエラー

| 症状 | 原因と対処 |
|---|---|
| `no such table` | `py init_db.py` を `appdev-bughunt` の中で実行していない |
| デバッガで止まらない | `flask run` が別に動いている。Ctrl + C で止めてから、デバッガで起動 |
| `python -m cProfile` で `No module named` | `python` ではなく `py -m cProfile fib.py 30`（Windows） |
