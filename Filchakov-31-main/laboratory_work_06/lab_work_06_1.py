import math

with open("laboratory_work_06/lab1_input.txt", "r", encoding="utf-8") as file:
    values = [
        float(line.strip())
        for line in file
        if line.strip() and not line.startswith("#")
    ]

with open("laboratory_work_06/lab1_output.txt", "w", encoding="utf-8") as file:
    file.write("       X          Z1          Z2\n")

    for x in values:
        try:
            z1 = (
                math.tan(x - math.pi / 2)
                * math.cos(3 * math.pi / 2 + x)
                - math.sin(3.5 * math.pi - x) ** 3
            ) / (
                math.cos(x - 0.5 * math.pi)
                * math.tan(1.5 * math.pi + x)
            )

            z2 = math.sin(x) ** 2

            file.write(f"{x:10.4f} {z1:12.6f} {z2:12.6f}\n")

        except (ValueError, ZeroDivisionError):
            file.write(f"{x:10.4f} Ошибка вычисления\n")