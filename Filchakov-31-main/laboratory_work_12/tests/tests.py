import sys  # здесь я подключаю нужный модуль или его часть
import unittest  # здесь я подключаю нужный модуль или его часть
from pathlib import Path  # здесь я подключаю нужный модуль или его часть

ROOT = Path(__file__).resolve().parents[1]  # здесь я сохраняю значение в переменную ROOT
sys.path.insert(0, str(ROOT))  # здесь я выполняю вызов или вычисление
sys.path.insert(0, str(ROOT.parent / "laboratory_work_11"))  # здесь я выполняю вызов или вычисление

from lexer import tokenize  # здесь я подключаю нужный модуль или его часть
from parser import Parser  # здесь я подключаю нужный модуль или его часть
from compiler import Compiler, CompileError  # здесь я подключаю нужный модуль или его часть
from vm import run, VMError  # здесь я подключаю нужный модуль или его часть


def compile_source(source):  # здесь я объявляю функцию compile_source
    tree = Parser(tokenize(source)).parse_program()  # здесь я сохраняю значение в переменную tree
    return Compiler().compile_program(tree)  # здесь я возвращаю результат из функции


class VMTests(unittest.TestCase):  # здесь я объявляю класс VMTests
    def test_arithmetic_and_order(self):  # здесь я объявляю функцию test_arithmetic_and_order
        src = "программа Т { печать(10 - 3); печать(12 / 3); } конец"  # здесь я сохраняю значение в переменную src
        c = compile_source(src)  # здесь я сохраняю значение в переменную c
        out = []  # здесь я сохраняю значение в переменную out
        run(c, output=out.append)  # здесь я выполняю вызов или вычисление
        self.assertEqual(out, [7, 4.0])  # здесь я выполняю вызов или вычисление

    def test_if_else_and_loop(self):  # здесь я объявляю функцию test_if_else_and_loop
        src = """
        программа Т {
            i : целое = 0;
            сумма : целое = 0;
            пока i < 4 {
                если i == 2 { сумма += 10; }
                иначе { сумма += i; }
                i += 1;
            }
            печать(сумма);
        } конец
        """
        c = compile_source(src)  # здесь я сохраняю значение в переменную c
        out = []  # здесь я сохраняю значение в переменную out
        run(c, output=out.append)  # здесь я выполняю вызов или вычисление
        self.assertEqual(out, [14])  # здесь я выполняю вызов или вычисление

    def test_stack_limit(self):  # здесь я объявляю функцию test_stack_limit
        src = "программа Т { печать(1 + 2); } конец"  # здесь я сохраняю значение в переменную src
        c = compile_source(src)  # здесь я сохраняю значение в переменную c
        with self.assertRaises(VMError):  # здесь я открываю ресурс и задаю работу с ним
            run(c, max_stack=1, output=lambda value: None)  # здесь я выполняю вызов или вычисление

    def test_division_by_zero(self):  # здесь я объявляю функцию test_division_by_zero
        src = "программа Т { печать(1 / 0); } конец"  # здесь я сохраняю значение в переменную src
        c = compile_source(src)  # здесь я сохраняю значение в переменную c
        with self.assertRaises(VMError):  # здесь я открываю ресурс и задаю работу с ним
            run(c, output=lambda value: None)  # здесь я выполняю вызов или вычисление

    def test_uninitialized_variable(self):  # здесь я объявляю функцию test_uninitialized_variable
        src = "программа Т { печать(x); } конец"  # здесь я сохраняю значение в переменную src
        with self.assertRaises(CompileError):  # здесь я открываю ресурс и задаю работу с ним
            compile_source(src)  # здесь я выполняю вызов или вычисление

    def test_stack_is_empty_after_halt(self):  # здесь я объявляю функцию test_stack_is_empty_after_halt
        src = "программа Т { x : целое = 5; печать(x); } конец"  # здесь я сохраняю значение в переменную src
        c = compile_source(src)  # здесь я сохраняю значение в переменную c
        out = []  # здесь я сохраняю значение в переменную out
        result = run(c, output=out.append)  # здесь я сохраняю значение в переменную result
        self.assertEqual(out, [5])  # здесь я выполняю вызов или вычисление
        self.assertEqual(result["peak_stack"], 1)  # здесь я выполняю вызов или вычисление


if __name__ == "__main__":  # здесь я проверяю условие
    unittest.main(verbosity=2)  # здесь я выполняю вызов или вычисление
