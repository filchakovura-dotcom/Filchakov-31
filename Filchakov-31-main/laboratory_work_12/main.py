import argparse  # здесь я подключаю нужный модуль или его часть
import sys  # здесь я подключаю нужный модуль или его часть
from pathlib import Path  # здесь я подключаю нужный модуль или его часть

ROOT = Path(__file__).resolve().parent.parent  # здесь я сохраняю значение в переменную ROOT
LAB11 = ROOT / "laboratory_work_11"  # здесь я сохраняю значение в переменную LAB11
if str(LAB11) not in sys.path:  # здесь я проверяю условие
    sys.path.insert(0, str(LAB11))  # здесь я вставляю элемент в нужную позицию

from lexer import tokenize, LexError  # здесь я подключаю нужный модуль или его часть
from parser import Parser, ParseError  # здесь я подключаю нужный модуль или его часть
from compiler import Compiler, CompileError  # здесь я подключаю нужный модуль или его часть
from vm import run, VMError  # здесь я подключаю нужный модуль или его часть
from disasm import disasm  # здесь я подключаю нужный модуль или его часть


def main():  # здесь я объявляю функцию main
    parser = argparse.ArgumentParser(  # здесь я сохраняю значение в переменную parser
        description="Компилятор в байткод и стековая виртуальная машина"  # здесь я сохраняю значение в переменную description
    )  # здесь я закрываю многострочную конструкцию
    parser.add_argument("source", nargs="?", default="laboratory_work_12/tests/example.src")  # здесь я выполняю вызов или вычисление
    parser.add_argument("--max-stack", type=int, default=256)  # здесь я выполняю вызов или вычисление
    args = parser.parse_args()  # здесь я сохраняю значение в переменную args

    try:  # здесь я начинаю обработку возможных ошибок
        source = Path(args.source).read_text(encoding="utf-8")  # здесь я считываю данные из файла
        tokens = tokenize(source)  # здесь я сохраняю значение в переменную tokens
        tree = Parser(tokens).parse_program()  # здесь я сохраняю значение в переменную tree
        compiler = Compiler().compile_program(tree)  # здесь я сохраняю значение в переменную compiler

        print(disasm(compiler))  # здесь я вывожу данные на экран
        print("\nРезультат выполнения:")  # здесь я вывожу данные на экран
        result = run(compiler, max_stack=args.max_stack)  # здесь я сохраняю значение в переменную result
        print(f"\nПиковая глубина стека: {result['peak_stack']}")  # здесь я вывожу данные на экран

    except (OSError, LexError, ParseError, CompileError, VMError, ValueError) as error:  # здесь я обрабатываю возникшую ошибку
        print(f"Ошибка: {error}")  # здесь я вывожу данные на экран
        raise SystemExit(1)  # здесь я вызываю исключение при ошибочной ситуации


if __name__ == "__main__":  # здесь я проверяю условие
    main()  # здесь я выполняю вызов или вычисление
