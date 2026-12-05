def square(x):
    y = x * x      # Process
    return y       # Output


# このファイルを直接実行したときだけ動く（import されたときは動かない）
if __name__ == '__main__':
    print(square(5))   # 引数 5 が Input
