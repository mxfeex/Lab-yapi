from math import exp, isfinite, ceil
import tkinter as tk
from tkinter import messagebox


def series(x, eps):
    # Сначала вычисляем exp(-t) на [0, 1], затем восстанавливаем масштаб.
    t = x * x
    if t > 745:
        return 0.0
    power = 1
    while t > 1:
        t /= 2
        power *= 2
    term = total = 1.0
    n = 0
    while abs(term) > eps / power:
        n += 1
        term *= -t / n
        total += term
    return total ** power


def points(a, b, step, eps, shift):
    if not all(map(isfinite, (a, b, step, eps, shift))):
        raise ValueError("Введите конечные числа.")
    if a >= b or step <= 0 or not 0 < eps < 1:
        raise ValueError("Нужно начало < конец, шаг > 0 и 0 < ε < 1.")
    if (b - a) / step > 10000:
        raise ValueError("Увеличьте шаг. Допускается до 10000 интервалов.")
    xs = [a + i * step for i in range(ceil((b - a) / step))] + [b]
    return [(x, series(x, eps), exp(-x*x) + shift) for x in xs]


def draw(canvas, data):
    canvas.delete("all")
    w = max(200, canvas.winfo_width() - 115)
    h = max(100, canvas.winfo_height() - 105)
    a, b = data[0][0], data[-1][0]
    low = min(min(y, z) for x, y, z in data)
    high = max(max(y, z) for x, y, z in data)
    pad = max(0.05, (high - low) * 0.08)
    low, high = low - pad, high + pad

    def X(x):
        return 80 + (x - a) / (b - a) * w

    def Y(y):
        return 52 + (high - y) / (high - low) * h

    for i in range(9):
        x = a + (b - a) * i / 8
        y = low + (high - low) * i / 8
        canvas.create_line(X(x), 52, X(x), 52+h, fill="#dde4eb")
        canvas.create_line(80, Y(y), 80+w, Y(y), fill="#dde4eb")
        canvas.create_text(X(x), 70+h, text=f"{x:.4g}")
        canvas.create_text(70, Y(y), text=f"{y:.4g}", anchor="e")
    x0 = X(max(a, min(b, 0)))
    y0 = Y(max(low, min(high, 0)))
    canvas.create_line(80, y0, w+93, y0, arrow="last")
    canvas.create_line(x0, h+52, x0, 38, arrow="last")
    canvas.create_text(w+102, y0, text="x")
    canvas.create_text(x0-12, 39, text="y")
    for j, color, label in [(1, "#1456ac", "Ряд Тейлора"),
                             (2, "#be4121", "exp(−x²) + b")]:
        canvas.create_text(150*j, 18, text=label, fill=color)
        coords = [(X(row[0]), Y(row[j])) for row in data]
        canvas.create_line(coords, fill=color, width=3, smooth=True,
                           dash=(7, 4) if j == 2 else ())


def main():
    root = tk.Tk()
    root.title("ЛР 8. Графики двух функций")
    root.geometry(f"{int(root.winfo_screenwidth()*.85)}x{int(root.winfo_screenheight()*.8)}")
    panel = tk.Frame(root)
    panel.pack(pady=10)
    fields = []
    for label, value in zip(("Начало", "Конец", "Шаг", "ε", "b"),
                            ("-3", "3", "0.05", "0.0001", "0.3")):
        tk.Label(panel, text=label).pack(side="left")
        entry = tk.Entry(panel, width=8)
        entry.insert(0, value)
        entry.pack(side="left")
        fields.append(entry)
    canvas = tk.Canvas(root, bg="white")
    canvas.pack(fill="both", expand=True)
    data = []

    def update():
        try:
            data[:] = points(*(float(f.get()) for f in fields))
            draw(canvas, data)
        except ValueError as error:
            messagebox.showerror("Ошибка ввода", str(error))

    tk.Button(panel, text="Построить", command=update).pack(side="left")
    canvas.bind("<Configure>", lambda event: data and draw(canvas, data))
    root.bind("<Return>", lambda event: update())
    update()
    root.mainloop()


if __name__ == "__main__":
    main()
