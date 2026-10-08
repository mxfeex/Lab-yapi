from math import isfinite, pi, sqrt
from random import Random


def function(x):
    if not isfinite(x):
        raise ValueError("X должен быть конечным числом.")
    if -10 <= x < -6:
        return -2 + sqrt(max(0.0, 4 - (x + 8) ** 2))
    if -6 <= x <= 2:
        return 0.5 * x + 1
    if 2 < x < 6:
        return 0.0
    if 6 <= x <= 8:
        return (x - 6) ** 2
    return None


def task1():
    try:
        x = float(input("Введите X = "))
        y = function(x)
        if y is None:
            print(
                "Для X = {0:.2f} функция не задана."
                .format(x)
            )
        else:
            print("X = {0:.2f} Y = {1:.6f}".format(x, y))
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


def task2():
    try:
        r = float(input("R = "))
        x = float(input("X = "))
        y = float(input("Y = "))
        result = (
            "попадает" if hit(x, y, r) else "не попадает"
        )
        print(
            "Точка ({0:.2f}; {1:.2f}) {2} в область."
            .format(x, y, result)
        )
    except ValueError as error:
        print("Ошибка:", error)


if __name__ == "__main__":
    tasks = [task1, task2]
    number = input("Номер задания (1–2): ")
    if number in ['1', '2']:
        tasks[int(number) - 1]()
    else:
        print("Такого задания нет.")
