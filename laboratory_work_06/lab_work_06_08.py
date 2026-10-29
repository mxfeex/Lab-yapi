from math import cos, isfinite, sin
from pathlib import Path


def calculate(x, y):
    if not (isfinite(x) and isfinite(y)):
        raise ValueError(
            "Аргументы должны быть конечными числами."
        )
    z1 = (
        cos(x) ** 4
        + sin(y) ** 2
        + 0.25 * sin(2 * x) ** 2
        - 1
    )
    z2 = sin(y + x) * sin(y - x)
    return z1, z2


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


def validate_matrix(matrix):
    if not matrix or not matrix[0]:
        raise ValueError("Матрица не должна быть пустой.")
    if any(len(row) != len(matrix[0]) for row in matrix):
        raise ValueError(
            "Все строки должны иметь одинаковую длину."
        )
    if any(
        type(value) is not int
        for row in matrix
        for value in row
    ):
        raise ValueError(
            "Элементы матрицы должны быть целыми."
        )


def column_characteristic(matrix, col):
    return sum(
        abs(row[col])
        for row in matrix
        if row[col] < 0 and row[col] % 2 != 0
    )


def sort_columns(matrix):
    validate_matrix(matrix)
    characteristics = [
        column_characteristic(matrix, j)
        for j in range(len(matrix[0]))
    ]
    order = sorted(
        range(len(matrix[0])),
        key=lambda j: characteristics[j],
    )
    return [
        [row[j] for j in order] for row in matrix
    ], characteristics


def sum_negative_columns(matrix):
    validate_matrix(matrix)
    total = 0
    for j in range(len(matrix[0])):
        if any(row[j] < 0 for row in matrix):
            total += sum(row[j] for row in matrix)
    return total


def read_sections(path):
    sections = {}
    current = None
    for raw in path.read_text(
        encoding="utf-8"
    ).splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        if line in ("LAB1", "LAB4", "LAB5"):
            if line in sections:
                raise ValueError(
                    "Раздел " + line + " указан дважды."
                )
            current = line
            sections[current] = []
        elif current is None:
            raise ValueError(
                "Данные должны начинаться с названия"
                " раздела."
            )
        else:
            sections[current].append(line)
    if set(sections) != {"LAB1", "LAB4", "LAB5"}:
        raise ValueError(
            "Нужны разделы LAB1, LAB4, LAB5."
        )
    return sections


def process(sections):
    result = ["Лабораторная работа 1, вариант 8"]
    if not sections["LAB1"]:
        raise ValueError(
            "Раздел LAB1 не должен быть пустым."
        )
    for line in sections["LAB1"]:
        x, y = map(float, line.split())
        z1, z2 = calculate(x, y)
        result.append(
            "x={0:g}; y={1:g}; z1={2:.6f}; z2={3:.6f}"
            .format(x, y, z1, z2)
        )
    lines = sections["LAB4"]
    if len(lines) != 2:
        raise ValueError(
            "Неверное число строк в разделе LAB4."
        )
    n = int(lines[0])
    arr = list(map(float, lines[1].split()))
    if len(arr) != n:
        raise ValueError(
            "Число элементов массива не совпадает с N."
        )
    number, between, changed = analyze(arr)
    result += [
        "",
        "Лабораторная работа 4, вариант 8",
        "Исходный массив: " + str(arr),
    ]
    result.append("Номер минимума: " + str(number))
    result.append(
        "Сумма между отрицательными: "
        + (
            "не определена"
            if between is None
            else "{0:.6f}".format(between)
        )
    )
    result.append(
        "Преобразованный массив: " + str(changed)
    )
    lines = sections["LAB5"]
    if not lines:
        raise ValueError("Пустой раздел LAB5.")
    m, n = map(int, lines[0].split())
    if (
        not (1 <= m <= 50 and 1 <= n <= 50)
        or len(lines) != m + 1
    ):
        raise ValueError(
            "Неверные размеры матрицы или число строк."
        )
    matrix = [
        list(map(int, line.split())) for line in lines[1:]
    ]
    if any(len(row) != n for row in matrix):
        raise ValueError(
            "Число элементов строки не совпадает с N."
        )
    result += [
        "",
        "Лабораторная работа 5, вариант 8",
        "Исходная матрица:",
    ]
    result += [
        " ".join("{0:5d}".format(x) for x in row)
        for row in matrix
    ]
    changed, characteristics = sort_columns(matrix)
    result.append(
        "Характеристики: " + str(characteristics)
    )
    result.append(
        "Сумма столбцов с отрицательными: "
        + str(sum_negative_columns(matrix))
    )
    result.append("Преобразованная матрица:")
    result += [
        " ".join("{0:5d}".format(x) for x in row)
        for row in changed
    ]
    return "\n".join(result) + "\n"


def main():
    folder = Path(__file__).resolve().parent
    try:
        sections = read_sections(
            folder / "input_variant_08.txt"
        )
        output = process(sections)
        (folder / "output_variant_08.txt").write_text(
            output, encoding="utf-8"
        )
        print(output, end="")
    except (OSError, ValueError) as error:
        print("Ошибка:", error)


if __name__ == "__main__":
    main()
