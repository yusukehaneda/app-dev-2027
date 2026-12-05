# fib.py：再帰でフィボナッチ数を求める（教科書 8.3.2）
# 実行：python -m cProfile fib.py 30
import sys


def fib(n):
    if n == 1 or n == 2:
        return 1
    return fib(n - 1) + fib(n - 2)


n = int(sys.argv[1]) if len(sys.argv) > 1 else 30
print(fib(n))
