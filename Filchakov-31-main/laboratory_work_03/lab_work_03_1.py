xb = float(input("Введите Xbeg: "))
xe = float(input("Введите Xend: "))
dx = float(input("Введите Dx: "))

if dx <= 0 or xb > xe:
    print("Некорректные входные данные")
    raise SystemExit

print(f"\nXbeg = {xb:.2f}  Xend = {xe:.2f}  Dx = {dx:.2f}")
print("+--------+--------+")
print("|   X    |   Y    |")
print("+--------+--------+")

x = xb

while x <= xe + dx * 1e-9:
    if x < -5:
        y = 1
    elif x < 0:
        y = -(3 / 5) * x - 2
    elif x < 2:
        y = -(4 - x ** 2) ** 0.5
    elif x < 4:
        y = x - 2
    elif x < 8:
        y = 2 + (4 - (x - 6) ** 2) ** 0.5
    else:
        y = 2

    print(f"| {x:6.2f} | {y:6.2f} |")
    x += dx

print("+--------+--------+")