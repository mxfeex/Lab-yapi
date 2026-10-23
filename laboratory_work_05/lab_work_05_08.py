from random import Random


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


def print_matrix(matrix, title):
    print(title)
    for row in matrix:
        print(" ".join("{0:5d}".format(x) for x in row))


def main():
    try:
        m = int(input("Количество строк M (1-50): "))
        n = int(input("Количество столбцов N (1-50): "))
        if not (1 <= m <= 50 and 1 <= n <= 50):
            raise ValueError(
                "Размеры должны быть от 1 до 50."
            )
        rng = Random()
        matrix = [
            [rng.randint(-9, 9) for _ in range(n)]
            for _ in range(m)
        ]
        result, characteristics = sort_columns(matrix)
        print_matrix(matrix, "Исходная матрица:")
        print("Характеристики:", characteristics)
        print(
            "Сумма столбцов с отрицательными:",
            sum_negative_columns(matrix),
        )
        print_matrix(
            result, "Матрица после перестановки столбцов:"
        )
    except ValueError as error:
        print("Ошибка:", error)


if __name__ == "__main__":
    main()
