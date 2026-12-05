# 第11回　オープンソースソフトウェア（教科書 第11章）

## 今日のゴール

- 自分のアプリが使っているライブラリの **ライセンス** を調べる
- 自分のリポジトリに **ライセンス** を付ける
- 他の人のリポジトリに **Issue**（バグ報告や改善の提案）を書く

開始時点のコード：[week10/finish](../week10/finish)（GitHub に載せた自分のリポジトリ）

## 演習（33分）

### 1. 使っているライブラリのライセンス（8分）

```
pip install pip-licenses
pip-licenses
```

表の `License` の列を見よう。MIT、BSD、Apache が多いはず。**GPL のものはある？**

`pip-licenses --format=markdown > licenses.md` で表をファイルに保存できます。

### 2. Flask のライセンスを読む（7分）

https://github.com/pallets/flask を開き、`LICENSE.txt` を読む（英語。機械翻訳を使ってよい）。

次の3つを manaba に書く：

1. 何をしてよいと書いてある？
2. 使う人が **しなければならない** ことは？
3. 「保証しない」と書いてあるのは、どの部分？

### 3. 自分のリポジトリにライセンスを付ける（8分）

1. GitHub で自分のリポジトリを開く
2. 「Add file」→「Create new file」→ ファイル名に `LICENSE` と入力
3. 右に出る「Choose a license template」から選ぶ（迷ったら **MIT License**）
4. 名前と年を確かめて「Review and submit」→「Commit changes」
5. 手元の PC で `git pull`（または VS Code の「同期」）

どれを選べばよいか迷ったら https://choosealicense.com/ を読む。

### 4. Issue を書く練習（10分）

隣の人のリポジトリを開き、「Issues」→「New issue」で、**バグ報告か改善の提案を1つ** 書く。

```
## 何をしたら
1. /events を開いた
2. タイトルを空にして「追加」を押した

## 何が起きたか
（実際に起きたこと。スクリーンショットがあれば貼る）

## どうなってほしいか
（期待すること）

## 環境
Windows 11 / Chrome
```

もらった Issue には返事を書こう。直したら「Close issue」。

> 相手は人間です。丁寧に書こう。オープンソースのコミュニティへの参加も、まずバグ報告から始まります。

## 提出（manaba）

- `pip-licenses` の結果のスクリーンショット
- 自分のリポジトリの `LICENSE` の URL
- 振り返り3行：自分のアプリのライセンスに、なぜそれを選んだか

## 次回までに

**第7回の企画シートを見直し、「必ず作る」機能を3つに絞っておく。** 第12回から自分のアプリを作ります。

## よくあるエラー

| 症状 | 原因と対処 |
|---|---|
| `pip-licenses` が見つからない | activate してから `pip install pip-licenses` |
| `UNKNOWN` と表示されるライブラリがある | ライブラリの情報にライセンスが書かれていない。PyPI のページで確かめる |
| GitHub で LICENSE を作ったら push できない | 手元が古い。`git pull` してから push |

参考：[finish/LICENSE](finish/LICENSE)（MIT License の例）
