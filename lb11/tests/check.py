import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from lexer import tokenize, LexError
from parser import Parser, ParseError

OK = 0
FAIL = 0


def run(src):
    try:
        tokens = tokenize(src)
        tree = Parser(tokens).parse_program()
        return tree, None
    except (LexError, ParseError) as error:
        return None, str(error)


def walk(node):
    yield node
    for attr in ("l", "r", "operand", "cond", "init", "expr"):
        value = getattr(node, attr, None)
        if value is not None:
            yield from walk(value)
    for attr in ("body", "then", "els", "args"):
        value = getattr(node, attr, None)
        if isinstance(value, list):
            for item in value:
                yield from walk(item)


def check(number, condition, name):
    global OK, FAIL
    if condition:
        OK += 1
        print(f"[{number:02d}] PASS {name}")
    else:
        FAIL += 1
        print(f"[{number:02d}] FAIL {name}")


src = "программа Т { x : целое = 2 + 3; } конец"
tree, err = run(src)
check(1, tree is not None and tree.kind == "Программа", "структура программы")

src = 'программа Т { x : целое; y : строка = "текст"; } конец'
tree, err = run(src)
decls = {n.name: n for n in walk(tree) if n.kind == "Объявл"} if tree else {}
check(2, tree is not None and decls["x"].init is None and decls["y"].init.kind == "Строка", "объявления")

src = "программа Т { a : вещ = 3.14; b : целое = 0x1F; c : целое = 0b1010; d : вещ = 1e-5; } конец"
tree, err = run(src)
decls = {n.name: n for n in walk(tree) if n.kind == "Объявл"} if tree else {}
check(3, tree is not None and decls["a"].init.value == 3.14 and decls["b"].init.value == 31 and decls["c"].init.value == 10 and decls["d"].init.value == 1e-5, "числовые литералы")

src = "программа Т { s = 2 + x * 3; } конец"
tree, err = run(src)
expr = tree.body[0].expr if tree else None
check(4, expr is not None and expr.op == "+" and expr.r.op == "*", "приоритет операций")

src = "программа Т { s = 1 - 2 - 3; } конец"
tree, err = run(src)
expr = tree.body[0].expr if tree else None
check(5, expr is not None and expr.l.kind == "БинОп" and expr.l.op == "-", "левая ассоциативность")

src = "программа Т { s = (2 + 3) * 4; } конец"
tree, err = run(src)
expr = tree.body[0].expr if tree else None
check(6, expr is not None and expr.op == "*" and expr.l.op == "+", "скобки")

src = "программа Т { s = -x + !y; } конец"
tree, err = run(src)
expr = tree.body[0].expr if tree else None
check(7, expr is not None and expr.l.kind == "УнОп" and expr.r.kind == "УнОп", "унарные операции")

src = "программа Т { если x != 3 && y > 0 || 1 == 2 { печать; } } конец"
tree, err = run(src)
expr = tree.body[0].cond if tree else None
check(8, expr is not None and expr.op == "||", "логические приоритеты")

src = 'программа Т { если x < 10 { печать(x); } иначе { печать("много"); } } конец'
tree, err = run(src)
node = tree.body[0] if tree else None
check(9, node is not None and node.kind == "Если" and len(node.then) == 1 and len(node.els) == 1, "если/иначе")

src = "программа Т { пока i < 5 { i += 1; } } конец"
tree, err = run(src)
node = tree.body[0] if tree else None
check(10, node is not None and node.kind == "Пока" and len(node.body) == 1, "цикл пока")

src = "программа Т { печать; печать(x); } конец"
tree, err = run(src)
check(11, tree is not None and tree.body[0].args == [] and tree.body[1].args[0].kind == "Имя", "печать")

src = "программа Т { возврат x * 2; } конец"
tree, err = run(src)
node = tree.body[0] if tree else None
check(12, node is not None and node.kind == "Возврат" and node.expr.op == "*", "возврат")

src = "программа Т { s += 1; s -= 2; } конец"
tree, err = run(src)
check(13, tree is not None and tree.body[0].op == "+=" and tree.body[1].op == "-=", "составные присваивания")

src = 'программа Т { печать("привет\\n"); } конец'
tree, err = run(src)
check(14, tree is not None and tree.body[0].args[0].value == "привет\n", "escape-последовательность")

src = "программа Т {\n  $\n} конец"
tree, err = run(src)
check(15, err is not None and err.startswith("LexError") and "[2:3]" in err, "лексическая ошибка")

src = 'программа Т { s : строка = "абв; } конец'
tree, err = run(src)
check(16, err is not None and "незакрытый" in err, "незакрытая строка")

src = 'программа Т { s : строка = "а\\qб"; } конец'
tree, err = run(src)
check(17, err is not None and "escape" in err, "ошибка escape")

src = "программа Т {\n  x : целое = 2\n} конец"
tree, err = run(src)
check(18, err is not None and err.startswith("ParseError") and "ожидалось ;" in err and "[3:1]" in err, "синтаксическая ошибка")

print(f"Итог: {OK}/{OK + FAIL}")
sys.exit(1 if FAIL else 0)
