import random


def create_matrix(n):
    return [
        [random.randint(1, 9) for _ in range(2 * n)]
        for _ in range(2 * n)
    ]


def print_matrix(matrix):
    for row in matrix:
        print(" ".join(f"{value:4}" for value in row))


def block_product(matrix, row_start, row_end, col_start, col_end):
    product = 1

    for i in range(row_start, row_end):
        for j in range(col_start, col_end):
            product *= matrix[i][j]

    return product


def rearrange_blocks(matrix, n):
    result = [[0] * (2 * n) for _ in range(2 * n)]

    # Перестановка диагонально противоположных блоков
    for i in range(n):
        for j in range(n):
            result[i][j] = matrix[i + n][j + n]
            result[i][j + n] = matrix[i + n][j]
            result[i + n][j] = matrix[i][j + n]
            result[i + n][j + n] = matrix[i][j]

    return result


def main():
    n = int(input("Введите n (от 1 до 10): "))

    if not 1 <= n <= 10:
        print("Некорректное значение n")
        return

    matrix = create_matrix(n)

    print("\nИсходная матрица:")
    print_matrix(matrix)

    products = {
        "Верхний левый блок": block_product(matrix, 0, n, 0, n),
        "Верхний правый блок": block_product(matrix, 0, n, n, 2 * n),
        "Нижний левый блок": block_product(matrix, n, 2 * n, 0, n),
        "Нижний правый блок": block_product(matrix, n, 2 * n, n, 2 * n),
    }

    print("\nПроизведения элементов исходных блоков:")
    for name, value in products.items():
        print(f"{name}: {value}")

    new_matrix = rearrange_blocks(matrix, n)

    print("\nМатрица после перестановки блоков:")
    print_matrix(new_matrix)


if __name__ == "__main__":
    main()