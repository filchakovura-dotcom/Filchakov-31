import random

n = int(input("Введите количество элементов N (от 2 до 30): "))

if not 2 <= n <= 30:
    print("N должно быть от 2 до 30")
    raise SystemExit

# Формирование строго убывающего массива
a = []

while len(a) < n:
    value = round(random.uniform(-5, 5), 4)
    if value not in a:
        a.append(value)

a.sort(reverse=True)

print("\nИсходный массив:")
print(*[f"{v:.4f}" for v in a])

# Ввод y
y = float(input("\nВведите Y: "))

if not a[-1] < y < a[0]:
    print("Y должно находиться между минимальным и максимальным элементами")
    raise SystemExit

# Поиск k: a[k] > y > a[k+1]
k = -1

for i in range(n - 1):
    if a[i] > y > a[i + 1]:
        k = i
        break

if k == -1:
    print("Не удалось найти подходящий интервал")
    raise SystemExit

print(f"\nНайдено: a[{k}] = {a[k]:.4f} > {y:.4f} > a[{k + 1}] = {a[k + 1]:.4f}")

# Сумма элементов после a[k]
total = 0

for i in range(k + 1, n):
    total += a[i]

print(f"Сумма элементов после a[{k}]: {total:.4f}")

# Сортировка элементов до a[k] по убыванию
for i in range(k):
    for j in range(k - i - 1):
        if a[j] < a[j + 1]:
            a[j], a[j + 1] = a[j + 1], a[j]

print("\nМассив после сортировки:")
print(*[f"{v:.4f}" for v in a])

print("\nЭлементы до a[k], упорядоченные по убыванию:")
print(*[f"{v:.4f}" for v in a[:k]])