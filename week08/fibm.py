# fibm.py：メモ化したフィボナッチ数（教科書 8.3.3）
# 実行：python -m cProfile fibm.py 30
import sys

memo = [None] * 100


def fibm(n):
    if n == 1 or n == 2:
        return 1
    if memo[n] is None:            # まだ計算していなければ
        memo[n] = fibm(n - 1) + fibm(n - 2)
    return memo[n]                 # 計算済みなら覚えた値を返す


n = int(sys.argv[1]) if len(sys.argv) > 1 else 30
print(fibm(n))
# 考えよう：python fibm.py 100 はエラーになる。なぜ？
