import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LAB11 = ROOT / "laboratory_work_11"
if str(LAB11) not in sys.path:
    sys.path.insert(0, str(LAB11))

from lexer import tokenize, LexError
from parser import Parser, ParseError
from compiler import Compiler, CompileError
from vm import run, VMError
from disasm import disasm


def main():
    parser = argparse.ArgumentParser(
        description="Компилятор в байткод и стековая виртуальная машина"
    )
    parser.add_argument("source", nargs="?", default=str(ROOT / "laboratory_work_12" / "tests" / "example.src"))
    parser.add_argument("--max-stack", type=int, default=256)
    args = parser.parse_args()

    try:
        source = Path(args.source).read_text(encoding="utf-8")
        tokens = tokenize(source)
        tree = Parser(tokens).parse_program()
        compiler = Compiler().compile_program(tree)

        print(disasm(compiler))
        print("\nРезультат выполнения:")
        result = run(compiler, max_stack=args.max_stack)
        print(f"\nПиковая глубина стека: {result['peak_stack']}")

    except (OSError, LexError, ParseError, CompileError, VMError, ValueError) as error:
        print(f"Ошибка: {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
