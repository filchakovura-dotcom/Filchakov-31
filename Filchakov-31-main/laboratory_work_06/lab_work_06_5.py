import random


with open("laboratory_work_06/lab5_input.txt", "r", encoding="utf-8") as file:
    lines = [
        line.strip()
        for line in file
        if line.strip() and not line.strip().startswith("#")
    ]

n = int(lines[0])

if not 1 <= n <= 10:
    raise ValueError("Размер блока должен быть от 1 до 10")


matrix = [
    [random.randint(1, 9) for _ in range(2 * n)]
    for _ in range(2 * n)
]


def block_product(matrix, r1, r2, c1, c2):
    product = 1

    for i in range(r1, r2):
        for j in range(c1, c2):
            product *= matrix[i][j]

    return product


def print_matrix(file, matrix):
    for row in matrix:
        file.write(" ".join(f"{value:4}" for value in row) + "\n")


result = [[0] * (2 * n) for _ in range(2 * n)]

for i in range(n):
    for j in range(n):
        result[i][j] = matrix[i + n][j + n]
        result[i][j + n] = matrix[i + n][j]
        result[i + n][j] = matrix[i][j + n]
        result[i + n][j + n] = matrix[i][j]


with open("laboratory_work_06/lab5_output.txt", "w", encoding="utf-8") as file:
    file.write("Исходная матрица:\n")
    print_matrix(file, matrix)

    file.write("\nПроизведения блоков:\n")
    file.write(
        f"Верхний левый: {block_product(matrix, 0, n, 0, n)}\n"
    )
    file.write(
        f"Верхний правый: {block_product(matrix, 0, n, n, 2 * n)}\n"
    )
    file.write(
        f"Нижний левый: {block_product(matrix, n, 2 * n, 0, n)}\n"
    )
    file.write(
        f"Нижний правый: {block_product(matrix, n, 2 * n, n, 2 * n)}\n"
    )

    file.write("\nМатрица после перестановки блоков:\n")
    print_matrix(file, result)

print("Готово! Результат записан в laboratory_work_06/lab5_output.txt")