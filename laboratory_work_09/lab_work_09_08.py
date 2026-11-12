import re

PATTERNS = [
    ("дата", r"\b(?:0[1-9]|[12]\d|3[01])\.(?:0[1-9]|1[0-2])\.(?:\d{4}|\d{2})\b"),
    ("время", r"(?<![\w.])(?:[01]\d|2[0-3])[:.][0-5]\d(?!\w|[:.]\d)"),
    ("целое число", r"(?<![\w.])[+-]?\d+(?!\w|\.\d)"),
    ("вещественное число", r"(?<![\w.])[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?![\w.])"),
    ("натуральные числа", r"\d*[1-9]\d*"),
    ("слова капсом", r"(?<![А-ЯЁA-Z])[А-ЯЁA-Z]{2,}(?![А-ЯЁA-Z])"),
    ("слова с русской буквой и цифрой после неё", r"\b\w*[А-Яа-яЁё]\w*\d\w*\b"),
    ("слова с большой русской или латинской буквы", r"\b[А-ЯЁA-Z]\w*"),
    ("слова с гласной", r"\b[АЕЁИОУЫЭЮЯаеёиоуыэюяAEIOUaeiou]\w*"),
]


def main():
    text = input("Введите текст: ")
    numbers_text = text
    for _, pattern in PATTERNS[:2]:
        numbers_text = re.sub(pattern, lambda match: " " * len(match[0]), numbers_text)
    for name, pattern in PATTERNS:
        source = numbers_text if name in ("целое число", "вещественное число") else text
        print(f"{name}: {re.findall(pattern, source)}")


if __name__ == "__main__":
    main()
