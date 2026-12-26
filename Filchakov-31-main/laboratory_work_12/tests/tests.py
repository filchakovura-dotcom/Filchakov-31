import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT.parent / "lb11"))

from lexer import tokenize
from parser import Parser
from compiler import Compiler, CompileError
from vm import run, VMError


def compile_source(source):
    tree = Parser(tokenize(source)).parse_program()
    return Compiler().compile_program(tree)


class VMTests(unittest.TestCase):
    def test_arithmetic_and_order(self):
        src = "программа Т { печать(10 - 3); печать(12 / 3); } конец"
        c = compile_source(src)
        out = []
        run(c, output=out.append)
        self.assertEqual(out, [7, 4.0])

    def test_if_else_and_loop(self):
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
        c = compile_source(src)
        out = []
        run(c, output=out.append)
        self.assertEqual(out, [14])

    def test_stack_limit(self):
        src = "программа Т { печать(1 + 2); } конец"
        c = compile_source(src)
        with self.assertRaises(VMError):
            run(c, max_stack=1, output=lambda value: None)

    def test_division_by_zero(self):
        src = "программа Т { печать(1 / 0); } конец"
        c = compile_source(src)
        with self.assertRaises(VMError):
            run(c, output=lambda value: None)

    def test_uninitialized_variable(self):
        src = "программа Т { печать(x); } конец"
        with self.assertRaises(CompileError):
            compile_source(src)

    def test_stack_is_empty_after_halt(self):
        src = "программа Т { x : целое = 5; печать(x); } конец"
        c = compile_source(src)
        out = []
        result = run(c, output=out.append)
        self.assertEqual(out, [5])
        self.assertEqual(result["peak_stack"], 1)


if __name__ == "__laboratory_work_12__":
    unittest.main(verbosity=2)
