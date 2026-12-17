import tkinter as tk
from tkinter import messagebox
import math


def function_y(x, eps):
    if abs(x) <= 1:
        return None

    total = 0.0
    n = 0

    while n < 100000:
        term = 2 / ((2 * n + 1) * x ** (2 * n + 1))
        total += term
        n += 1

        next_term = 2 / ((2 * n + 1) * x ** (2 * n + 1))
        remainder = abs(next_term) / (1 - 1 / (x * x))

        if remainder < eps:
            break

    return total


def function_z(x, b):
    if abs(x) >= 1:
        return None

    return 0.5 * math.log((1 + x) / (1 - x)) + b


def draw_graph():
    try:
        x_min = float(entry_xmin.get())
        x_max = float(entry_xmax.get())
        dx = float(entry_dx.get())
        eps = float(entry_eps.get())
        b = float(entry_b.get())

        if x_min >= x_max or dx <= 0 or eps <= 0:
            raise ValueError

    except ValueError:
        messagebox.showerror("Ошибка", "Проверьте введённые значения.")
        return

    points_y = []
    points_z = []

    x = x_min
    while x <= x_max:
        if abs(x) > 1:
            y = function_y(x, eps)
            if y is not None and math.isfinite(y):
                points_y.append((x, y))

        if abs(x) < 1:
            z = function_z(x, b)
            if z is not None and math.isfinite(z):
                points_z.append((x, z))

        x += dx

    canvas.delete("all")

    all_points = points_y + points_z

    if not all_points:
        messagebox.showerror(
            "Ошибка",
            "На выбранном интервале нет точек для построения."
        )
        return

    width = canvas.winfo_width()
    height = canvas.winfo_height()

    left, right = 65, width - 25
    top, bottom = 45, height - 55

    y_values = [p[1] for p in all_points]
    y_min, y_max = min(y_values), max(y_values)

    if y_min == y_max:
        y_min -= 1
        y_max += 1

    padding = (y_max - y_min) * 0.1
    y_min -= padding
    y_max += padding

    def screen_x(x):
        return left + (x - x_min) / (x_max - x_min) * (right - left)

    def screen_y(y):
        return bottom - (y - y_min) / (y_max - y_min) * (bottom - top)

    canvas.create_text(
        width / 2, 20,
        text="Лабораторная работа №8 — вариант 6",
        font=("Arial", 14, "bold")
    )

    canvas.create_line(left, top, left, bottom, fill="black")
    canvas.create_line(left, bottom, right, bottom, fill="black")

    if x_min <= 0 <= x_max:
        sx = screen_x(0)
        canvas.create_line(sx, top, sx, bottom, fill="gray")

    if y_min <= 0 <= y_max:
        sy = screen_y(0)
        canvas.create_line(left, sy, right, sy, fill="gray")

    def draw_points(points, color):
        segment = []

        def finish_segment():
            if len(segment) >= 2:
                coords = []
                for px, py in segment:
                    coords.extend((px, py))
                canvas.create_line(*coords, fill=color, width=2)

        previous_x = None

        for px, py in points:
            sx, sy = screen_x(px), screen_y(py)

            if previous_x is not None and px - previous_x > dx * 1.5:
                finish_segment()
                segment.clear()

            segment.append((sx, sy))
            previous_x = px

        finish_segment()

    draw_points(points_y, "blue")
    draw_points(points_z, "red")

    canvas.create_text(right - 90, top + 10, text="y(x)", fill="blue")
    canvas.create_text(right - 90, top + 30, text="z(x)", fill="red")


root = tk.Tk()
root.title("Лабораторная работа №8 — вариант 6")
root.geometry("1000x700")
root.minsize(700, 500)

canvas = tk.Canvas(root, bg="white")
canvas.pack(fill="both", expand=True, padx=10, pady=10)

controls = tk.Frame(root)
controls.pack(pady=10)

fields = [
    ("X нач.", "-3"),
    ("X кон.", "3"),
    ("Шаг dx", "0.01"),
    ("Точность ε", "0.0001"),
    ("Смещение b", "1")
]

entries = []

for i, (label, value) in enumerate(fields):
    tk.Label(controls, text=label).grid(row=0, column=i, padx=5)
    entry = tk.Entry(controls, width=10)
    entry.grid(row=1, column=i, padx=5)
    entry.insert(0, value)
    entries.append(entry)

entry_xmin, entry_xmax, entry_dx, entry_eps, entry_b = entries

tk.Button(
    controls,
    text="Рисовать",
    command=draw_graph
).grid(row=1, column=5, padx=10)

tk.Button(
    controls,
    text="Выход",
    command=root.destroy
).grid(row=1, column=6, padx=5)

root.after(300, draw_graph)
root.mainloop()