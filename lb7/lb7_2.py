import turtle
import random

def inside(x, y):
    f = x ** 3 - 4 * x ** 2 + x + 6

    if -1 <= x < 1:
        return 2 * x + 2 <= y <= f

    if 1 <= x <= 4:
        return f <= y <= 2 * x + 2

    return False


xmin, xmax = -2, 5
ymin, ymax = -2, 11
N = 10000

screen = turtle.Screen()
screen.setup(900, 700)
screen.setworldcoordinates(xmin, ymin, xmax, ymax)
screen.title("Лабораторная работа №7 — Задание 2")

pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()
pen.penup()

hits = 0

for _ in range(N):
    x = random.uniform(xmin, xmax)
    y = random.uniform(ymin, ymax)

    if inside(x, y):
        hits += 1
        pen.goto(x, y)
        pen.dot(3, "green")
    else:
        pen.goto(x, y)
        pen.dot(2, "lightblue")

estimated_area = (xmax - xmin) * (ymax - ymin) * hits / N
real_area = 253 / 12
accuracy = abs(estimated_area - real_area) / real_area * 100

print(f"Количество испытаний: {N}")
print(f"Попаданий: {hits}")
print(f"Оценка площади: {estimated_area:.4f}")
print(f"Реальная площадь: {real_area:.4f}")
print(f"Погрешность: {accuracy:.2f}%")

screen.mainloop()