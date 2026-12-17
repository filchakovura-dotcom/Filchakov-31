import sys
from pathlib import Path

from lexer import Lexer, LexError


def print_token_table(tokens):
    print(f"{'№':>4}  {'Тип':<8}  {'Значение':<30}  {'Строка':>6}  {'Столбец':>7}")
    print("-" * 75)

    for number, token in enumerate(tokens, start=1):
        print(
            f"{number:>4}  {token.type:<8}  "
            f"{token.value!r:<30}  "
            f"{token.line:>6}  {token.col:>7}"
        )


if len(sys.argv) != 2:
    print("Использование: python main.py tests/positive.src")
    sys.exit(1)

source_path = Path(sys.argv[1])

try:
    source = source_path.read_text(encoding="utf-8")
    tokens = Lexer(source).tokenize()
    print_token_table(tokens)

except OSError as error:
    print(f"Ошибка чтения файла: {error}")
    sys.exit(1)

except LexError as error:
    print(
        f"Лексическая ошибка [{error.line}:{error.col}]: {error}"
    )
    sys.exit(1)