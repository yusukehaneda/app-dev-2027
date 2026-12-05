from square import square


def cli():
    x = int(input('x = '))   # Input（キーボード）
    y = square(x)            # Process（レベル0の関数を利用）
    print(f'y = {y}')        # Output（画面）


cli()
