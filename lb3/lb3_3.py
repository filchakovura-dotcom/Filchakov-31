def calculate_series(x, eps):
    if not (-1 < x <= 1):
        raise ValueError("Для ряда требуется -1 < x <= 1")

    total = 1.0
    term = 1.0
    n = 0

    while True:
        n += 1
        term *= -x * (3 * n - 2) / (3 * n)
        total += term

        if abs(term) < eps:
            break

        if n >= 1_000_000:
            raise ValueError("Не удалось достичь заданной точности")

    return total, n


xb = float(input("Введите Xbeg: "))
xe = float(input("Введите Xend: "))
dx = float(input("Введите Dx: "))
eps = float(input("Введите точность Eps: "))

if dx <= 0 or xb > xe or eps <= 0:
    print("Некорректные входные данные")
    raise SystemExit

print("\n+--------+--------------+----------+")
print("|   X    |      Y       |    N     |")
print("+--------+--------------+----------+")

x = xb

while x <= xe + dx * 1e-9:
    try:
        y, n = calculate_series(x, eps)
        print(f"| {x:6.2f} | {y:12.8f} | {n:8d} |")
    except ValueError as error:
        print(f"| {x:6.2f} | {str(error):26} |")

    x += dx

print("+--------+--------------+----------+")