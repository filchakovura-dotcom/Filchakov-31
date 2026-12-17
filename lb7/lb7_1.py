import math
import turtle


def function(x):
    if x < -5:
        return 1
    elif x < 0:
        return -(3 / 5) * x - 2
    elif x < 2:
        return -math.sqrt(4 - x ** 2)
    elif x < 4:
        return x - 2
    elif x < 8:
        return 2 + math.sqrt(4 - (x - 6) ** 2)
    return 2


screen = turtle.Screen()
screen.setup(1000, 650)
screen.setworldcoordinates(-12, -5, 12, 5)
screen.title("Лабораторная работа №7 — Задание 1")

pen = turtle.Turtle()
pen.speed(0)
pen.hideturtle()

pen.color("black")
pen.penup()
pen.goto(-12, 0)
pen.pendown()
pen.goto(12, 0)

pen.penup()
pen.goto(0, -5)
pen.pendown()
pen.goto(0, 5)

for x in range(-12, 13):
    pen.penup()
    pen.goto(x, -0.15)
    pen.pendown()
    pen.goto(x, 0.15)
    pen.penup()
    pen.goto(x, -0.5)
    pen.write(str(x), align="center")

pen.color("green")
pen.width(2)

steps = 2000
x_min, x_max = -12, 12
dx = (x_max - x_min) / steps

pen.penup()
for i in range(steps + 1):
    x = x_min + i * dx
    y = function(x)

    if x in (-5, 0, 2, 4, 8):
        pen.penup()
    else:
        pen.goto(x, y)
        pen.pendown()

screen.mainloop()