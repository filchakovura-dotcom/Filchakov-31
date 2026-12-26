from tokens import KW, ID, INT, FLOAT, STR, OP, SEP, EOF  # здесь я подключаю нужный модуль или его часть
from ast_nodes import (  # здесь я подключаю нужный модуль или его часть
    Программа, Объявл, Присв, Если, Пока, Печать, Возврат,  # здесь я продолжаю перечисление значений
    Блок, БинОп, УнОп, Число, Строка, Имя  # здесь я продолжаю выполнение этой части программы
)  # здесь я закрываю многострочную конструкцию

TYPES = {"целое", "цел", "вещ", "вещественное", "строка"}  # здесь я сохраняю значение в переменную TYPES


class ParseError(Exception):  # здесь я объявляю класс ParseError
    def __init__(self, msg, tok):  # здесь я объявляю функцию __init__
        super().__init__(msg)  # здесь я выполняю вызов или вычисление
        self.msg, self.tok = msg, tok  # здесь я продолжаю выполнение этой части программы

    def where(self):  # здесь я объявляю функцию where
        return f"[{self.tok.line}:{self.tok.col}]"  # здесь я возвращаю результат из функции

    def __str__(self):  # здесь я объявляю функцию __str__
        return f"ParseError {self.where()}: {self.msg}"  # здесь я возвращаю результат из функции


class Parser:  # здесь я объявляю класс Parser
    def __init__(self, toks):  # здесь я объявляю функцию __init__
        self.toks = toks  # здесь я продолжаю выполнение этой части программы
        self.pos = 0  # здесь я продолжаю выполнение этой части программы

    def peek(self, k=0):  # здесь я объявляю функцию peek
        j = self.pos + k  # здесь я сохраняю значение в переменную j
        return self.toks[j] if j < len(self.toks) else self.toks[-1]  # здесь я возвращаю результат из функции

    def next(self):  # здесь я объявляю функцию next
        t = self.peek()  # здесь я сохраняю значение в переменную t
        if t.kind != EOF:  # здесь я проверяю условие
            self.pos += 1  # здесь я продолжаю выполнение этой части программы
        return t  # здесь я возвращаю результат из функции

    def match(self, kind, val=None):  # здесь я объявляю функцию match
        t = self.peek()  # здесь я сохраняю значение в переменную t
        if t.kind == kind and (val is None or t.value == val):  # здесь я проверяю условие
            self.pos += 1  # здесь я продолжаю выполнение этой части программы
            return t  # здесь я возвращаю результат из функции
        return None  # здесь я возвращаю результат из функции

    def expect(self, kind, val=None):  # здесь я объявляю функцию expect
        t = self.match(kind, val)  # здесь я сохраняю значение в переменную t
        if t is None:  # здесь я проверяю условие
            want = val if val is not None else kind  # здесь я сохраняю значение в переменную want
            raise ParseError(  # здесь я вызываю исключение при ошибочной ситуации
                f"ожидалось {want}, получено {self.peek().value!r}",  # здесь я продолжаю перечисление значений
                self.peek()  # здесь я выполняю вызов или вычисление
            )  # здесь я закрываю многострочную конструкцию
        return t  # здесь я возвращаю результат из функции

    def parse_program(self):  # здесь я объявляю функцию parse_program
        self.expect(KW, "программа")  # здесь я выполняю вызов или вычисление
        name = self.expect(ID)  # здесь я сохраняю значение в переменную name
        self.expect(SEP, "{")  # здесь я выполняю вызов или вычисление
        body = self.parse_statements()  # здесь я сохраняю значение в переменную body
        self.expect(SEP, "}")  # здесь я выполняю вызов или вычисление
        t = self.peek()  # здесь я сохраняю значение в переменную t
        if not ((t.kind == KW or t.kind == ID) and t.value == "конец"):  # здесь я проверяю условие
            raise ParseError("ожидалось 'конец'", self.peek())  # здесь я вызываю исключение при ошибочной ситуации
        self.pos += 1  # здесь я продолжаю выполнение этой части программы
        if self.peek().kind != EOF:  # здесь я проверяю условие
            raise ParseError("лишние токены после 'конец'", self.peek())  # здесь я вызываю исключение при ошибочной ситуации
        return Программа(name=name.value, body=body)  # здесь я возвращаю результат из функции

    def parse_statements(self):  # здесь я объявляю функцию parse_statements
        out = []  # здесь я сохраняю значение в переменную out
        while True:  # здесь у меня цикл выполняется пока условие истинно
            t = self.peek()  # здесь я сохраняю значение в переменную t
            if t.kind == EOF:  # здесь я проверяю условие
                break  # здесь я прерываю текущий цикл
            if t.kind == SEP and t.value == "}":  # здесь я проверяю условие
                break  # здесь я прерываю текущий цикл
            out.append(self.parse_statement())  # здесь я добавляю элемент в список
        return out  # здесь я возвращаю результат из функции

    def parse_statement(self):  # здесь я объявляю функцию parse_statement
        t = self.peek()  # здесь я сохраняю значение в переменную t
        if t.kind == KW and t.value == "если":  # здесь я проверяю условие
            return self.parse_if()  # здесь я возвращаю результат из функции
        if t.kind == KW and t.value == "пока":  # здесь я проверяю условие
            return self.parse_while()  # здесь я возвращаю результат из функции
        if t.kind == KW and t.value == "печать":  # здесь я проверяю условие
            return self.parse_print()  # здесь я возвращаю результат из функции
        if t.kind == KW and t.value == "возврат":  # здесь я проверяю условие
            return self.parse_return()  # здесь я возвращаю результат из функции
        if t.kind == SEP and t.value == "{":  # здесь я проверяю условие
            return self.parse_block()  # здесь я возвращаю результат из функции
        if t.kind == ID:  # здесь я проверяю условие
            nxt = self.peek(1)  # здесь я сохраняю значение в переменную nxt
            if nxt.kind == SEP and nxt.value == ":":  # здесь я проверяю условие
                return self.parse_decl()  # здесь я возвращаю результат из функции
            return self.parse_assign()  # здесь я возвращаю результат из функции
        raise ParseError(f"неожиданный токен {t.value!r}", t)  # здесь я вызываю исключение при ошибочной ситуации

    def parse_block(self):  # здесь я объявляю функцию parse_block
        self.expect(SEP, "{")  # здесь я выполняю вызов или вычисление
        body = self.parse_statements()  # здесь я сохраняю значение в переменную body
        self.expect(SEP, "}")  # здесь я выполняю вызов или вычисление
        return Блок(body=body)  # здесь я возвращаю результат из функции

    def parse_decl(self):  # здесь я объявляю функцию parse_decl
        name = self.expect(ID)  # здесь я сохраняю значение в переменную name
        self.expect(SEP, ":")  # здесь я выполняю вызов или вычисление
        t = self.peek()  # здесь я сохраняю значение в переменную t
        if t.kind == KW and t.value in TYPES:  # здесь я проверяю условие
            self.pos += 1  # здесь я продолжаю выполнение этой части программы
            typ = t.value  # здесь я сохраняю значение в переменную typ
        else:  # здесь я задаю действия для остальных случаев
            raise ParseError("ожидался тип", t)  # здесь я вызываю исключение при ошибочной ситуации
        init = None  # здесь я сохраняю значение в переменную init
        if self.match(OP, "="):  # здесь я проверяю условие
            init = self.parse_expression()  # здесь я сохраняю значение в переменную init
        self.expect(SEP, ";")  # здесь я выполняю вызов или вычисление
        return Объявл(name=name.value, typ=typ, init=init)  # здесь я возвращаю результат из функции

    def parse_assign(self):  # здесь я объявляю функцию parse_assign
        name = self.expect(ID)  # здесь я сохраняю значение в переменную name
        t = self.peek()  # здесь я сохраняю значение в переменную t
        if t.kind == OP and t.value in ("=", "+=", "-="):  # здесь я проверяю условие
            self.pos += 1  # здесь я продолжаю выполнение этой части программы
            expr = self.parse_expression()  # здесь я сохраняю значение в переменную expr
            self.expect(SEP, ";")  # здесь я выполняю вызов или вычисление
            return Присв(name=name.value, op=t.value, expr=expr)  # здесь я возвращаю результат из функции
        raise ParseError(  # здесь я вызываю исключение при ошибочной ситуации
            f"ожидался оператор присваивания, получено {t.value!r}", t  # здесь я продолжаю выполнение этой части программы
        )  # здесь я закрываю многострочную конструкцию

    def parse_if(self):  # здесь я объявляю функцию parse_if
        self.next()  # здесь я выполняю вызов или вычисление
        cond = self.parse_expression()  # здесь я сохраняю значение в переменную cond
        self.expect(SEP, "{")  # здесь я выполняю вызов или вычисление
        then = self.parse_statements()  # здесь я сохраняю значение в переменную then
        self.expect(SEP, "}")  # здесь я выполняю вызов или вычисление
        els = None  # здесь я сохраняю значение в переменную els
        if self.match(KW, "иначе"):  # здесь я проверяю условие
            self.expect(SEP, "{")  # здесь я выполняю вызов или вычисление
            els = self.parse_statements()  # здесь я сохраняю значение в переменную els
            self.expect(SEP, "}")  # здесь я выполняю вызов или вычисление
        return Если(cond=cond, then=then, els=els)  # здесь я возвращаю результат из функции

    def parse_while(self):  # здесь я объявляю функцию parse_while
        self.next()  # здесь я выполняю вызов или вычисление
        cond = self.parse_expression()  # здесь я сохраняю значение в переменную cond
        self.expect(SEP, "{")  # здесь я выполняю вызов или вычисление
        body = self.parse_statements()  # здесь я сохраняю значение в переменную body
        self.expect(SEP, "}")  # здесь я выполняю вызов или вычисление
        return Пока(cond=cond, body=body)  # здесь я возвращаю результат из функции

    def parse_print(self):  # здесь я объявляю функцию parse_print
        self.match(KW, "печать")  # здесь я выполняю вызов или вычисление
        args = []  # здесь я сохраняю значение в переменную args
        if self.match(OP, "("):  # здесь я проверяю условие
            if not (self.peek().kind == OP and self.peek().value == ")"):  # здесь я проверяю условие
                args.append(self.parse_expression())  # здесь я добавляю элемент в список
                while self.match(SEP, ","):  # здесь у меня цикл выполняется пока условие истинно
                    args.append(self.parse_expression())  # здесь я добавляю элемент в список
            self.expect(OP, ")")  # здесь я выполняю вызов или вычисление
        self.expect(SEP, ";")  # здесь я выполняю вызов или вычисление
        return Печать(args=args)  # здесь я возвращаю результат из функции

    def parse_return(self):  # здесь я объявляю функцию parse_return
        self.match(KW, "возврат")  # здесь я выполняю вызов или вычисление
        expr = None  # здесь я сохраняю значение в переменную expr
        if not (self.peek().kind == SEP and self.peek().value == ";"):  # здесь я проверяю условие
            expr = self.parse_expression()  # здесь я сохраняю значение в переменную expr
        self.expect(SEP, ";")  # здесь я выполняю вызов или вычисление
        return Возврат(expr=expr)  # здесь я возвращаю результат из функции

    def parse_expression(self):  # здесь я объявляю функцию parse_expression
        return self.parse_or()  # здесь я возвращаю результат из функции

    def parse_or(self):  # здесь я объявляю функцию parse_or
        node = self.parse_and()  # здесь я сохраняю значение в переменную node
        while self.peek().kind == OP and self.peek().value == "||":  # здесь у меня цикл выполняется пока условие истинно
            op = self.next().value  # здесь я сохраняю значение в переменную op
            node = БинОп(op=op, l=node, r=self.parse_and())  # здесь я сохраняю значение в переменную node
        return node  # здесь я возвращаю результат из функции

    def parse_and(self):  # здесь я объявляю функцию parse_and
        node = self.parse_cmp()  # здесь я сохраняю значение в переменную node
        while self.peek().kind == OP and self.peek().value == "&&":  # здесь у меня цикл выполняется пока условие истинно
            op = self.next().value  # здесь я сохраняю значение в переменную op
            node = БинОп(op=op, l=node, r=self.parse_cmp())  # здесь я сохраняю значение в переменную node
        return node  # здесь я возвращаю результат из функции

    def parse_cmp(self):  # здесь я объявляю функцию parse_cmp
        node = self.parse_sum()  # здесь я сохраняю значение в переменную node
        while self.peek().kind == OP and self.peek().value in (  # здесь у меня цикл выполняется пока условие истинно
            "==", "!=", "<", ">", "<=", ">="  # здесь я продолжаю выполнение этой части программы
        ):  # здесь я начинаю новый блок команд
            op = self.next().value  # здесь я сохраняю значение в переменную op
            node = БинОп(op=op, l=node, r=self.parse_sum())  # здесь я сохраняю значение в переменную node
        return node  # здесь я возвращаю результат из функции

    def parse_sum(self):  # здесь я объявляю функцию parse_sum
        node = self.parse_term()  # здесь я сохраняю значение в переменную node
        while self.peek().kind == OP and self.peek().value in ("+", "-"):  # здесь у меня цикл выполняется пока условие истинно
            op = self.next().value  # здесь я сохраняю значение в переменную op
            node = БинОп(op=op, l=node, r=self.parse_term())  # здесь я сохраняю значение в переменную node
        return node  # здесь я возвращаю результат из функции

    def parse_term(self):  # здесь я объявляю функцию parse_term
        node = self.parse_unary()  # здесь я сохраняю значение в переменную node
        while self.peek().kind == OP and self.peek().value in ("*", "/", "%"):  # здесь у меня цикл выполняется пока условие истинно
            op = self.next().value  # здесь я сохраняю значение в переменную op
            node = БинОп(op=op, l=node, r=self.parse_unary())  # здесь я сохраняю значение в переменную node
        return node  # здесь я возвращаю результат из функции

    def parse_unary(self):  # здесь я объявляю функцию parse_unary
        t = self.peek()  # здесь я сохраняю значение в переменную t
        if t.kind == OP and t.value in ("!", "-", "+"):  # здесь я проверяю условие
            self.pos += 1  # здесь я продолжаю выполнение этой части программы
            return УнОп(op=t.value, operand=self.parse_unary())  # здесь я возвращаю результат из функции
        return self.parse_primary()  # здесь я возвращаю результат из функции

    def parse_primary(self):  # здесь я объявляю функцию parse_primary
        t = self.peek()  # здесь я сохраняю значение в переменную t
        if t.kind == INT:  # здесь я проверяю условие
            self.pos += 1  # здесь я продолжаю выполнение этой части программы
            return Число(value=int(t.value))  # здесь я возвращаю результат из функции
        if t.kind == FLOAT:  # здесь я проверяю условие
            self.pos += 1  # здесь я продолжаю выполнение этой части программы
            return Число(value=float(t.value))  # здесь я возвращаю результат из функции
        if t.kind == STR:  # здесь я проверяю условие
            self.pos += 1  # здесь я продолжаю выполнение этой части программы
            return Строка(value=t.value)  # здесь я возвращаю результат из функции
        if t.kind == ID:  # здесь я проверяю условие
            self.pos += 1  # здесь я продолжаю выполнение этой части программы
            return Имя(name=t.value)  # здесь я возвращаю результат из функции
        if t.kind == OP and t.value == "(":  # здесь я проверяю условие
            self.pos += 1  # здесь я продолжаю выполнение этой части программы
            node = self.parse_expression()  # здесь я сохраняю значение в переменную node
            self.expect(OP, ")")  # здесь я выполняю вызов или вычисление
            return node  # здесь я возвращаю результат из функции
        raise ParseError(f"неожиданный токен {t.value!r}", t)  # здесь я вызываю исключение при ошибочной ситуации
