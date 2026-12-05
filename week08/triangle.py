# triangle.py：偶数段を飛ばして、* の三角形を描きたい（教科書 8.2.1）
# このプログラムにはバグがあります。デバッグプリントで原因を探そう
# 実行：python triangle.py
#       python triangle.py > nul        （Windows：標準出力を捨てて、デバッグプリントだけ見る）
#       python triangle.py > /dev/null  （Mac）
import sys

n = 10
for i in range(1, n + 1):
    t = '*' * i
    print(t, file=sys.stderr)    # デバッグプリント（標準エラー出力へ）
    if t % 2 != 0:
        print(t)
