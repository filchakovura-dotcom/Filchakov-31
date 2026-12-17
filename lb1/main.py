import math


def calculate(x):
    z1 = (
        math.tan(x - math.pi / 2)
        * math.cos(3 * math.pi / 2 + x)
        - math.sin(3.5 * math.pi - x) ** 3
    ) / (
        math.cos(x - 0.5 * math.pi)
        * math.tan(1.5 * math.pi + x)
    )

    z2 = math.sin(x) ** 2

    return z1, z2


x = float(input("Введите значение x в радианах: "))

try:
    z1, z2 = calculate(x)
    print(f"z1 = {z1:.6f}")
    print(f"z2 = {z2:.6f}")
except (ValueError, ZeroDivisionError):
    print("Ошибка: для этого значения x вычисление невозможно.")