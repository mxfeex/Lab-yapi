from types import SimpleNamespace
from math import floor, isfinite, log10, pi, sqrt
from random import Random
import turtle as tr


def function(x):
    if -10 <= x < -6:
        return -2 + sqrt(max(0.0, 4 - (x + 8) ** 2))
    if -6 <= x <= 2:
        return 0.5 * x + 1
    if 2 < x < 6:
        return 0.0
    if 6 <= x <= 8:
        return (x - 6) ** 2
    return None


def hit(x, y, r):
    if (
        not all(isfinite(value) for value in (x, y, r))
        or r <= 0
    ):
        raise ValueError(
            "Координаты должны быть конечными, R > 0."
        )
    right = x >= 0 and x * x + y * y <= r * r
    top = -r <= x <= 0 and -x <= y <= r
    bottom = -r <= x <= 0 and -r <= y <= x
    return right or top or bottom


def series(x, eps):
    if not isfinite(x) or x <= 1:
        raise ValueError(
            "Для варианта 8 необходимо X > 1."
        )
    if not isfinite(eps) or not 0 < eps < 1:
        raise ValueError(
            "Точность должна удовлетворять 0 < Eps < 1."
        )
    term = -1 / x
    total = pi / 2 + term
    n = 0
    while abs(term) >= eps:
        if n >= 2000000:
            raise ValueError(
                "Ряд сходится слишком медленно: увеличьте"
                " X или Eps."
            )
        term *= -(2 * n + 1) / ((2 * n + 3) * x * x)
        total += term
        n += 1
    return total, n + 1


def curve_points(xmin, xmax, step, task, eps=1e-3):
    if not all(isfinite(x) for x in (xmin, xmax, step)):
        raise ValueError(
            "Границы и шаг должны быть конечными."
        )
    if xmin >= xmax or step <= 0:
        raise ValueError(
            "Нужны Xmin < Xmax и положительный шаг."
        )
    count = (xmax - xmin) / step
    if not isfinite(count) or count > 10000:
        raise ValueError(
            "Допускается не более 10001 точки графика."
        )
    if task == 3 and not 0 < eps <= 1e-3:
        raise ValueError(
            "Для графика ряда нужно 0 < Eps <= 0.001."
        )
    xs = [
        xmin + i * step for i in range(int(count) + 1)
    ] + [xmax]
    if task == 1:
        xs += [
            x
            for x in (-10, -6, 2, 6, 8)
            if xmin <= x <= xmax
        ]
    points = []
    for x in sorted(set(xs)):
        y = (
            function(x)
            if task == 1
            else series(x, eps)[0]
        )
        points.append((x, y))
    if not any(y is not None for _, y in points):
        raise ValueError(
            "На этом интервале функция не задана."
        )
    return points


def monte_carlo(r, count=10000, seed_value=None):
    hit(0, 0, r)
    if not 1 <= count <= 10000:
        raise ValueError(
            "Число испытаний должно быть от 1 до 10000."
        )
    radius = r
    rng = Random(seed_value)
    points = []
    inside = 0
    for _ in range(count):
        x = rng.uniform(-radius, radius)
        y = rng.uniform(-radius, radius)
        ok = hit(x, y, r)
        inside += int(ok)
        points.append((x, y, ok))
    estimated = 4 * radius * radius * inside / count
    exact = r * r * (pi / 2 + 1)
    error = abs(estimated - exact) / exact * 100
    return points, estimated, exact, error


def tick_step(span):
    power = 10 ** floor(log10(span / 7))
    for factor in (1, 2, 5, 10):
        if span / (factor * power) <= 8:
            return factor * power
    return power


def draw_axes(pen, bounds):
    xmin, ymin, xmax, ymax = bounds
    xzero = min(max(0, xmin), xmax)
    yzero = min(max(0, ymin), ymax)
    pen.color("black")
    for start, end in (
        ((xmin, yzero), (xmax, yzero)),
        ((xzero, ymin), (xzero, ymax)),
    ):
        pen.penup()
        pen.goto(start)
        pen.pendown()
        pen.goto(end)
    pen.penup()
    dx, dy = (xmax - xmin) / 100, (ymax - ymin) / 100
    for axis, low, high in (
        (0, xmin, xmax),
        (1, ymin, ymax),
    ):
        step = tick_step(high - low)
        value = (floor(low / step) + 1) * step
        while value < high - step / 3:
            if axis == 0:
                pen.goto(value, yzero - dy)
                pen.pendown()
                pen.goto(value, yzero + dy)
                pen.penup()
                pen.goto(value, yzero - 4 * dy)
            else:
                pen.goto(xzero - dx, value)
                pen.pendown()
                pen.goto(xzero + dx, value)
                pen.penup()
                pen.goto(xzero + 2 * dx, value)
            pen.write(
                "{0:g}".format(value),
                font=("Arial", 10, "normal"),
            )
            value += step
    pen.goto(xmax - 3 * dx, yzero + 2 * dy)
    pen.write("X", font=("Arial", 12, "bold"))
    pen.goto(xzero + 2 * dx, ymax - 4 * dy)
    pen.write("Y", font=("Arial", 12, "bold"))


def draw(args):
    if args.task == 2:
        points, area, exact, error = monte_carlo(
            args.r, args.points, args.seed
        )
        radius = args.r
        bounds = (-radius, -radius, radius, radius)
        title = "Монте-Карло: вариант 8"
        summary = (
            "N={0}; S={1:.5f}; Sточн={2:.5f};"
            " ошибка={3:.3f}%".format(
                args.points, area, exact, error
            )
        )
        print(summary)
    else:
        default = (-10, 8) if args.task == 1 else (1.1, 5)
        xmin = (
            default[0] if args.xmin is None else args.xmin
        )
        xmax = (
            default[1] if args.xmax is None else args.xmax
        )
        points = curve_points(
            xmin, xmax, args.step, args.task, args.eps
        )
        ys = [y for _, y in points if y is not None]
        bounds = (xmin, min(ys), xmax, max(ys))
        if bounds[1] == bounds[3]:
            pad = max(1.0, abs(bounds[1]) * 0.1)
            bounds = (
                xmin,
                bounds[1] - pad,
                xmax,
                bounds[3] + pad,
            )
        title = (
            "Кусочная функция"
            if args.task == 1
            else "Ряд Тейлора"
        )
        title += ": вариант 8"
        summary = (
            "Eps={0:g}".format(args.eps)
            if args.task == 3
            else ""
        )
    screen = tr.Screen()
    screen.setup(width=0.88, height=0.88)
    screen.title(title)
    screen.tracer(0, 0)
    xmin, ymin, xmax, ymax = bounds
    width, height = xmax - xmin, max(ymax - ymin, 1e-6)
    xmin, xmax = xmin - width * 0.12, xmax + width * 0.12
    ymin, ymax = (
        ymin - height * 0.18,
        ymax + height * 0.28,
    )
    if args.task == 2:
        ratio = (
            screen.window_width() / screen.window_height()
        )
        cx, cy = (xmin + xmax) / 2, (ymin + ymax) / 2
        half_height = max(
            (ymax - ymin) / 2, (xmax - xmin) / (2 * ratio)
        )
        xmin, xmax = (
            cx - half_height * ratio,
            cx + half_height * ratio,
        )
        ymin, ymax = cy - half_height, cy + half_height
    screen.setworldcoordinates(xmin, ymin, xmax, ymax)
    pen = tr.Turtle(visible=False)
    pen.speed(0)
    draw_axes(pen, bounds)
    pen.penup()
    pen.goto(
        (xmin + xmax) / 2, ymax - (ymax - ymin) * 0.06
    )
    pen.write(
        title, align="center", font=("Arial", 14, "bold")
    )
    if args.task == 2:
        for x, y, ok in points:
            if ok:
                pen.goto(x, y)
                pen.dot(2, "#176b45")
        pen.goto(
            (xmin + xmax) / 2, ymin + (ymax - ymin) * 0.02
        )
        pen.write(
            summary,
            align="center",
            font=("Arial", 10, "normal"),
        )
    else:
        pen.color("#176b45")
        pen.width(2)
        previous = None
        for x, y in points:
            if y is None:
                pen.penup()
                previous = None
                continue
            if (
                args.task == 1
                and previous is not None
                and previous <= 2 < x
            ):
                pen.penup()
                pen.goto(2, 0)
                pen.pendown()
            pen.goto(x, y)
            pen.pendown()
            previous = x
        if summary:
            pen.penup()
            pen.goto(
                (xmin + xmax) / 2,
                ymin + (ymax - ymin) * 0.02,
            )
            pen.write(
                summary,
                align="center",
                font=("Arial", 11, "normal"),
            )
    screen.update()
    screen.mainloop()


def main():
    try:
        task = int(input("1 — график, 2 — площадь, 3 — ряд: "))
        if task not in (1, 2, 3):
            raise ValueError("Выберите задание от 1 до 3.")
        args = SimpleNamespace(task=task, eps=0.001, seed=None)
        if task == 2:
            args.r = float(input("Радиус: "))
            args.points = int(input("Число точек (1–10000): "))
        else:
            args.xmin = float(input("Начало интервала: "))
            args.xmax = float(input("Конец интервала: "))
            args.step = float(input("Шаг: "))
        draw(args)
    except (ValueError, tr.Terminator) as error:
        print("Ошибка:", error)


if __name__ == "__main__":
    main()
