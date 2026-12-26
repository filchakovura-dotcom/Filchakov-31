import turtle


def calculate_series(x, eps=0.001):
    if not -1 < x <= 1:
        raise ValueError("x должен принадлежать интервалу (-1; 1]")

    total = 1.0
    term = 1.0
    n = 0

    while True:
        n += 1
        term *= -x * (3 * n - 2) / (3 * n)
        total += term

        if abs(term) < eps:
            break

        if n >= 100000:
            break

    return total


screen = turtle.Screen()
screen.setup(1000, 650)
screen.setworldcoordinates(-1.1, -0.5, 1.1, 3.5)
screen.title("Лабораторная работа №7 — Задание 3, вариант 26")

pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()

pen.color("black")
pen.penup()
pen.goto(-1.1, 0)
pen.pendown()
pen.goto(1.1, 0)

pen.penup()
pen.goto(0, -0.5)
pen.pendown()
pen.goto(0, 3.5)

pen.color("blue")
pen.width(2)

x = -0.9
dx = 0.005
pen.penup()

while x <= 1:
    y = calculate_series(x)
    pen.goto(x, y)
    pen.pendown()
    x += dx

screen.mainloop()