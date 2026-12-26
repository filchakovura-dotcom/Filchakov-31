import math

x = float(input("Введите X: "))

if -7 <= x <= -6:
    y = -2 * x - 14

elif -6 < x <= -2:
    y = -2 + math.sqrt(4 - (x + 4) ** 2)

elif -2 < x <= 2:
    y = math.log2(x + 2)

elif 2 < x <= 4:
    y = math.sqrt(1 - (x - 3) ** 2)

else:
    print("X находится вне области определения")
    exit()

print(f"X = {x:.2f}, Y = {y:.6f}")