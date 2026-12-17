x = float(input("Введите X: "))
y = float(input("Введите Y: "))
r = float(input("Введите R: "))

if r <= 0:
    print("Радиус должен быть положительным")
else:
    circle = x ** 2 + y ** 2

    region_1 = (
        0 <= x <= r
        and 0 <= y <= r
        and circle >= r ** 2
    )

    region_2 = (
        -r <= x <= 0
        and 0 <= y <= r
        and y >= x + r
        and circle <= r ** 2
    )

    region_3 = (
        -r <= x <= 0
        and -r <= y <= 0
        and circle >= r ** 2
    )

    region_4 = (
        0 <= x <= r
        and -r <= y <= 0
        and circle <= r ** 2
    )

    if region_1 or region_2 or region_3 or region_4:
        print("Точка попадает в область")
    else:
        print("Точка не попадает в область")