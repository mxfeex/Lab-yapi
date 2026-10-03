from math import cos, isfinite, sin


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


def main():
    try:
        x = float(input("Введите x (радианы): "))
        y = float(input("Введите y (радианы): "))
        z1, z2 = calculate(x, y)
        print("x = {0:.2f} y = {1:.2f}".format(x, y))
        print("z1 = {0:.6f}\nz2 = {1:.6f}".format(z1, z2))
    except ValueError as error:
        print("Ошибка:", error)


if __name__ == "__main__":
    main()
