import random

r = float(input("Введите радиус R: "))

if r <= 0:
    print("Радиус должен быть положительным")
    raise SystemExit

print("\n    X       Y       Результат")
print("--------------------------------")

for i in range(10):
    x = random.uniform(-r, r)
    y = random.uniform(-r, r)

    circle = x ** 2 + y ** 2

    region_1 = (
        x >= 0 and y >= 0
        and circle >= r ** 2
    )

    region_2 = (
        x <= 0 and y >= 0
        and circle <= r ** 2
        and y >= x + r
    )

    region_3 = (
        x <= 0 and y <= 0
        and circle >= r ** 2
    )

    region_4 = (
        x >= 0 and y <= 0
        and circle <= r ** 2
    )

    hit = region_1 or region_2 or region_3 or region_4

    result = "Да" if hit else "Нет"
    print(f"{x:7.2f} {y:7.2f}       {result}")