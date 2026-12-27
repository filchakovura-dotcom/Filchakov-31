import random

with open("laboratory_work_06/lab4_input.txt", "r", encoding="utf-8") as file:
    lines = [line.strip() for line in file if line.strip() and not line.startswith("#")]

n = int(lines[0])
y = float(lines[1])

if not 2 <= n <= 100:
    raise ValueError("N должно быть от 2 до 100")

a = sorted(random.sample(range(-1000, 1001), n), reverse=True)
result = []

result.append("Исходный массив:")
result.append(str(a))

if not a[-1] < y < a[0]:
    result.append("Y не находится между элементами массива")
else:
    k = next(
        i for i in range(n - 1)
        if a[i] > y > a[i + 1]
    )

    total = sum(a[k + 1:])
    a[:k] = sorted(a[:k], reverse=True)

    result.append(f"Найденный интервал: {a[k]} > {y} > {a[k + 1]}")
    result.append(f"Сумма элементов после найденного элемента: {total}")
    result.append("Массив после обработки:")
    result.append(str(a))

with open("laboratory_work_06/lab4_output.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(result))