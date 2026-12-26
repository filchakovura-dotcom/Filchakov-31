import os  # здесь я подключаю нужный модуль или его часть
import sys  # здесь я подключаю нужный модуль или его часть

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # здесь я вставляю элемент в нужную позицию

from lexer import tokenize, LexError  # здесь я подключаю нужный модуль или его часть
from parser import Parser, ParseError  # здесь я подключаю нужный модуль или его часть

OK = 0  # здесь я сохраняю значение в переменную OK
FAIL = 0  # здесь я сохраняю значение в переменную FAIL


def run(src):  # здесь я объявляю функцию run
    try:  # здесь я начинаю обработку возможных ошибок
        tokens = tokenize(src)  # здесь я сохраняю значение в переменную tokens
        tree = Parser(tokens).parse_program()  # здесь я сохраняю значение в переменную tree
        return tree, None  # здесь я возвращаю результат из функции
    except (LexError, ParseError) as error:  # здесь я обрабатываю возникшую ошибку
        return None, str(error)  # здесь я возвращаю результат из функции


def walk(node):  # здесь я объявляю функцию walk
    yield node  # здесь я передаю очередное значение из генератора
    for attr in ("l", "r", "operand", "cond", "init", "expr"):  # здесь у меня цикл перебирает элементы
        value = getattr(node, attr, None)  # здесь я сохраняю значение в переменную value
        if value is not None:  # здесь я проверяю условие
            yield from walk(value)  # здесь я передаю очередное значение из генератора
    for attr in ("body", "then", "els", "args"):  # здесь у меня цикл перебирает элементы
        value = getattr(node, attr, None)  # здесь я сохраняю значение в переменную value
        if isinstance(value, list):  # здесь я проверяю условие
            for item in value:  # здесь у меня цикл перебирает элементы
                yield from walk(item)  # здесь я передаю очередное значение из генератора


def check(number, condition, name):  # здесь я объявляю функцию check
    global OK, FAIL  # здесь я указываю область видимости переменной
    if condition:  # здесь я проверяю условие
        OK += 1  # здесь я изменяю значение переменной OK
        print(f"[{number:02d}] PASS {name}")  # здесь я вывожу данные на экран
    else:  # здесь я задаю действия для остальных случаев
        FAIL += 1  # здесь я изменяю значение переменной FAIL
        print(f"[{number:02d}] FAIL {name}")  # здесь я вывожу данные на экран


src = "программа Т { x : целое = 2 + 3; } конец"  # здесь я сохраняю значение в переменную src
tree, err = run(src)  # здесь я выполняю вызов или вычисление
check(1, tree is not None and tree.kind == "Программа", "структура программы")  # здесь я выполняю вызов или вычисление

src = 'программа Т { x : целое; y : строка = "текст"; } конец'  # здесь я сохраняю значение в переменную src
tree, err = run(src)  # здесь я выполняю вызов или вычисление
decls = {n.name: n for n in walk(tree) if n.kind == "Объявл"} if tree else {}  # здесь я сохраняю значение в переменную decls
check(2, tree is not None and decls["x"].init is None and decls["y"].init.kind == "Строка", "объявления")  # здесь я выполняю вызов или вычисление

src = "программа Т { a : вещ = 3.14; b : целое = 0x1F; c : целое = 0b1010; d : вещ = 1e-5; } конец"  # здесь я сохраняю значение в переменную src
tree, err = run(src)  # здесь я выполняю вызов или вычисление
decls = {n.name: n for n in walk(tree) if n.kind == "Объявл"} if tree else {}  # здесь я сохраняю значение в переменную decls
check(3, tree is not None and decls["a"].init.value == 3.14 and decls["b"].init.value == 31 and decls["c"].init.value == 10 and decls["d"].init.value == 1e-5, "числовые литералы")  # здесь я выполняю вызов или вычисление

src = "программа Т { s = 2 + x * 3; } конец"  # здесь я сохраняю значение в переменную src
tree, err = run(src)  # здесь я выполняю вызов или вычисление
expr = tree.body[0].expr if tree else None  # здесь я сохраняю значение в переменную expr
check(4, expr is not None and expr.op == "+" and expr.r.op == "*", "приоритет операций")  # здесь я выполняю вызов или вычисление

src = "программа Т { s = 1 - 2 - 3; } конец"  # здесь я сохраняю значение в переменную src
tree, err = run(src)  # здесь я выполняю вызов или вычисление
expr = tree.body[0].expr if tree else None  # здесь я сохраняю значение в переменную expr
check(5, expr is not None and expr.l.kind == "БинОп" and expr.l.op == "-", "левая ассоциативность")  # здесь я выполняю вызов или вычисление

src = "программа Т { s = (2 + 3) * 4; } конец"  # здесь я сохраняю значение в переменную src
tree, err = run(src)  # здесь я выполняю вызов или вычисление
expr = tree.body[0].expr if tree else None  # здесь я сохраняю значение в переменную expr
check(6, expr is not None and expr.op == "*" and expr.l.op == "+", "скобки")  # здесь я выполняю вызов или вычисление

src = "программа Т { s = -x + !y; } конец"  # здесь я сохраняю значение в переменную src
tree, err = run(src)  # здесь я выполняю вызов или вычисление
expr = tree.body[0].expr if tree else None  # здесь я сохраняю значение в переменную expr
check(7, expr is not None and expr.l.kind == "УнОп" and expr.r.kind == "УнОп", "унарные операции")  # здесь я выполняю вызов или вычисление

src = "программа Т { если x != 3 && y > 0 || 1 == 2 { печать; } } конец"  # здесь я сохраняю значение в переменную src
tree, err = run(src)  # здесь я выполняю вызов или вычисление
expr = tree.body[0].cond if tree else None  # здесь я сохраняю значение в переменную expr
check(8, expr is not None and expr.op == "||", "логические приоритеты")  # здесь я выполняю вызов или вычисление

src = 'программа Т { если x < 10 { печать(x); } иначе { печать("много"); } } конец'  # здесь я сохраняю значение в переменную src
tree, err = run(src)  # здесь я выполняю вызов или вычисление
node = tree.body[0] if tree else None  # здесь я сохраняю значение в переменную node
check(9, node is not None and node.kind == "Если" and len(node.then) == 1 and len(node.els) == 1, "если/иначе")  # здесь я выполняю вызов или вычисление

src = "программа Т { пока i < 5 { i += 1; } } конец"  # здесь я сохраняю значение в переменную src
tree, err = run(src)  # здесь я выполняю вызов или вычисление
node = tree.body[0] if tree else None  # здесь я сохраняю значение в переменную node
check(10, node is not None and node.kind == "Пока" and len(node.body) == 1, "цикл пока")  # здесь я выполняю вызов или вычисление

src = "программа Т { печать; печать(x); } конец"  # здесь я сохраняю значение в переменную src
tree, err = run(src)  # здесь я выполняю вызов или вычисление
check(11, tree is not None and tree.body[0].args == [] and tree.body[1].args[0].kind == "Имя", "печать")  # здесь я выполняю вызов или вычисление

src = "программа Т { возврат x * 2; } конец"  # здесь я сохраняю значение в переменную src
tree, err = run(src)  # здесь я выполняю вызов или вычисление
node = tree.body[0] if tree else None  # здесь я сохраняю значение в переменную node
check(12, node is not None and node.kind == "Возврат" and node.expr.op == "*", "возврат")  # здесь я выполняю вызов или вычисление

src = "программа Т { s += 1; s -= 2; } конец"  # здесь я сохраняю значение в переменную src
tree, err = run(src)  # здесь я выполняю вызов или вычисление
check(13, tree is not None and tree.body[0].op == "+=" and tree.body[1].op == "-=", "составные присваивания")  # здесь я выполняю вызов или вычисление

src = 'программа Т { печать("привет\\n"); } конец'  # здесь я сохраняю значение в переменную src
tree, err = run(src)  # здесь я выполняю вызов или вычисление
check(14, tree is not None and tree.body[0].args[0].value == "привет\n", "escape-последовательность")  # здесь я выполняю вызов или вычисление

src = "программа Т {\n  $\n} конец"  # здесь я сохраняю значение в переменную src
tree, err = run(src)  # здесь я выполняю вызов или вычисление
check(15, err is not None and err.startswith("LexError") and "[2:3]" in err, "лексическая ошибка")  # здесь я выполняю вызов или вычисление

src = 'программа Т { s : строка = "абв; } конец'  # здесь я сохраняю значение в переменную src
tree, err = run(src)  # здесь я выполняю вызов или вычисление
check(16, err is not None and "незакрытый" in err, "незакрытая строка")  # здесь я выполняю вызов или вычисление

src = 'программа Т { s : строка = "а\\qб"; } конец'  # здесь я сохраняю значение в переменную src
tree, err = run(src)  # здесь я выполняю вызов или вычисление
check(17, err is not None and "escape" in err, "ошибка escape")  # здесь я выполняю вызов или вычисление

src = "программа Т {\n  x : целое = 2\n} конец"  # здесь я сохраняю значение в переменную src
tree, err = run(src)  # здесь я выполняю вызов или вычисление
check(18, err is not None and err.startswith("ParseError") and "ожидалось ;" in err and "[3:1]" in err, "синтаксическая ошибка")  # здесь я выполняю вызов или вычисление

print(f"Итог: {OK}/{OK + FAIL}")  # здесь я вывожу данные на экран
sys.exit(1 if FAIL else 0)  # здесь я выполняю вызов или вычисление
