# crash.py：デバッガで止めて中を見る（教科書 8.2.2）
# 実行：python -m pdb crash.py
#   (Pdb) b inverse    ← inverse 関数にブレークポイント
#   (Pdb) c            ← そこまで進む
#   (Pdb) p x          ← x の中身を表示
#   (Pdb) q            ← 終了


def inverse(x):
    return 1 / x


for v in [4, 2, 1, 0]:
    print(inverse(v))
