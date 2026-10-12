from math import isfinite, pi, sqrt
from random import Random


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


def arguments(xb, xe, dx):
    if not all(isfinite(value) for value in (xb, xe, dx)):
        raise ValueError(
            "Границы и шаг должны быть конечными."
        )
    if dx <= 0 or xb > xe:
        raise ValueError("Нужны Dx > 0 и Xbeg <= Xend.")
    count = (xe - xb) / dx
    if not isfinite(count) or count > 10000:
        raise ValueError(
            "В таблице допускается не более 10001 строки."
        )
    for i in range(int(count + 1e-10) + 1):
        yield min(xe, xb + i * dx)


def task1():
    try:
        xb = float(input("Xbeg = "))
        xe = float(input("Xend = "))
        dx = float(input("Dx = "))
        xs = list(arguments(xb, xe, dx))
        print("Таблица значений функции")
        print(
            "Xbeg={0:g}; Xend={1:g}; Dx={2:g}".format(
                xb, xe, dx
            )
        )
        print("+-----------+-------------+")
        print("|     X     |      Y      |")
        print("+-----------+-------------+")
        for x in xs:
            y = function(x)
            text = (
                "---"
                if y is None
                else "{0:.6f}".format(y)
            )
            print("|{0:10.4f} |{1:>12} |".format(x, text))
        print("+-----------+-------------+")
    except ValueError as error:
        print("Ошибка:", error)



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


def shots(r, count=10, seed_value=None):
    hit(0, 0, r)
    rng = Random(seed_value)
    radius = r
    result = []
    for _ in range(count):
        x = rng.uniform(-radius, radius)
        y = rng.uniform(-radius, radius)
        result.append((x, y, hit(x, y, r)))
    return result


def task2():
    try:
        r = float(input("R = "))
        print("Десять случайных выстрелов")
        print("  N       X         Y       Результат")
        for i, (x, y, ok) in enumerate(shots(r), 1):
            print(
                "{0:3d} {1:9.4f} {2:9.4f}   {3}".format(
                    i,
                    x,
                    y,
                    "Попадает" if ok else "Не попадает",
                )
            )
    except ValueError as error:
        print("Ошибка:", error)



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


def task3():
    try:
        xb = float(input("Xbeg = "))
        xe = float(input("Xend = "))
        dx = float(input("Dx = "))
        eps = float(input("Eps = "))
        xs = list(arguments(xb, xe, dx))
        series(xb, eps)
        print("arctg(x), X > 1; Eps={0:g}".format(eps))
        print("       X             Y       Число членов")
        for x in xs:
            y, count = series(x, eps)
            print(
                "{0:9.4f} {1:13.8f} {2:12d}".format(
                    x, y, count
                )
            )
    except ValueError as error:
        print("Ошибка:", error)


if __name__ == "__main__":
    tasks = [task1, task2, task3]
    number = input("Номер задания (1–3): ")
    if number in ['1', '2', '3']:
        tasks[int(number) - 1]()
    else:
        print("Такого задания нет.")
