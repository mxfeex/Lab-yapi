from math import isfinite
from random import Random


def analyze(arr):
    if not 1 <= len(arr) <= 30 or not all(
        isfinite(x) for x in arr
    ):
        raise ValueError(
            "Нужны 1-30 конечных элементов массива."
        )
    min_index = 0
    first = second = None
    for i in range(len(arr)):
        if arr[i] < arr[min_index]:
            min_index = i
        if arr[i] < 0:
            if first is None:
                first = i
            elif second is None:
                second = i
    between = None
    if second is not None:
        between = 0.0
        for i in range(first + 1, second):
            between += arr[i]
    small, other = [], []
    for value in arr:
        if abs(value) <= 1:
            small.append(value)
        else:
            other.append(value)
    return min_index + 1, between, small + other


def main():
    try:
        n = int(input("Количество элементов N (1-30): "))
        if not 1 <= n <= 30:
            raise ValueError("N должно быть от 1 до 30.")
        rng = Random()
        arr = [rng.uniform(-5, 5) for _ in range(n)]
        number, between, result = analyze(arr)
        print("Исходный массив:")
        print(" ".join("{0:.3f}".format(x) for x in arr))
        print("Номер минимального элемента:", number)
        if between is None:
            print(
                "Сумма не определена: меньше двух"
                " отрицательных элементов."
            )
        else:
            print(
                "Сумма между отрицательными: {0:.6f}"
                .format(between)
            )
        print("Преобразованный массив:")
        print(
            " ".join("{0:.3f}".format(x) for x in result)
        )
    except ValueError as error:
        print("Ошибка:", error)


if __name__ == "__main__":
    main()
