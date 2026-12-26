from dataclasses import dataclass  # здесь я подключаю нужный модуль или его часть


@dataclass  # здесь я подключаю автоматическое создание методов класса
class Instruction:  # здесь я объявляю класс Instruction
    op: str  # здесь я сохраняю значение в переменную op
    arg: int | None = None  # здесь я сохраняю значение в переменную arg


class CompileError(Exception):  # здесь я объявляю класс CompileError
    pass  # здесь я оставляю блок без дополнительных действий


class Compiler:  # здесь я объявляю класс Compiler
    def __init__(self):  # здесь я объявляю функцию __init__
        self.code = []  # здесь я продолжаю выполнение этой части программы
        self.consts = []  # здесь я продолжаю выполнение этой части программы
        self.names = {}  # здесь я продолжаю выполнение этой части программы
        self.initialized = set()  # здесь я выполняю вызов или вычисление

    def emit(self, op, arg=None):  # здесь я объявляю функцию emit
        self.code.append(Instruction(op, arg))  # здесь я добавляю элемент в список
        return len(self.code) - 1  # здесь я возвращаю результат из функции

    def const_index(self, value):  # здесь я объявляю функцию const_index
        if value not in self.consts:  # здесь я проверяю условие
            self.consts.append(value)  # здесь я добавляю элемент в список
        return self.consts.index(value)  # здесь я возвращаю результат из функции

    def var_index(self, name):  # здесь я объявляю функцию var_index
        if name not in self.names:  # здесь я проверяю условие
            self.names[name] = len(self.names)  # здесь я выполняю вызов или вычисление
        return self.names[name]  # здесь я возвращаю результат из функции

    def compile_expr(self, node):  # здесь я объявляю функцию compile_expr
        kind = node.kind  # здесь я сохраняю значение в переменную kind

        if kind == "Число":  # здесь я проверяю условие
            self.emit("LOAD_CONST", self.const_index(node.value))  # здесь я выполняю вызов или вычисление
        elif kind == "Строка":  # здесь я проверяю следующее условие
            self.emit("LOAD_CONST", self.const_index(node.value))  # здесь я выполняю вызов или вычисление
        elif kind == "Имя":  # здесь я проверяю следующее условие
            if node.name not in self.initialized:  # здесь я проверяю условие
                raise CompileError(f"переменная '{node.name}' не объявлена или не инициализирована")  # здесь я вызываю исключение при ошибочной ситуации
            self.emit("LOAD_VAR", self.var_index(node.name))  # здесь я выполняю вызов или вычисление
        elif kind == "БинОп":  # здесь я проверяю следующее условие
            self.compile_expr(node.l)  # здесь я выполняю вызов или вычисление
            self.compile_expr(node.r)  # здесь я выполняю вызов или вычисление
            operations = {  # здесь я сохраняю значение в переменную operations
                "+": "ADD", "-": "SUB", "*": "MUL", "/": "DIV",  # здесь я продолжаю перечисление значений
                "==": "EQ", "!=": "NE", "<": "LT", "<=": "LE",  # здесь я продолжаю перечисление значений
                ">": "GT", ">=": "GE",  # здесь я продолжаю перечисление значений
                "%": "MOD", "&&": "AND", "||": "OR"  # здесь я продолжаю выполнение этой части программы
            }  # здесь я закрываю многострочную конструкцию
            if node.op not in operations:  # здесь я проверяю условие
                raise CompileError(f"неподдерживаемая операция: {node.op}")  # здесь я вызываю исключение при ошибочной ситуации
            self.emit(operations[node.op])  # здесь я выполняю вызов или вычисление
        elif kind == "УнОп":  # здесь я проверяю следующее условие
            self.compile_expr(node.operand)  # здесь я выполняю вызов или вычисление
            if node.op == "-":  # здесь я проверяю условие
                self.emit("UMINUS")  # здесь я выполняю вызов или вычисление
            elif node.op == "+":  # здесь я проверяю следующее условие
                pass  # здесь я оставляю блок без дополнительных действий
            elif node.op == "!":  # здесь я проверяю следующее условие
                self.emit("NOT")  # здесь я выполняю вызов или вычисление
            else:  # здесь я задаю действия для остальных случаев
                raise CompileError(f"неподдерживаемая унарная операция: {node.op}")  # здесь я вызываю исключение при ошибочной ситуации
        else:  # здесь я задаю действия для остальных случаев
            raise CompileError(f"неизвестный узел выражения: {kind}")  # здесь я вызываю исключение при ошибочной ситуации

    def compile_stmt(self, node):  # здесь я объявляю функцию compile_stmt
        kind = node.kind  # здесь я сохраняю значение в переменную kind

        if kind == "Объявл":  # здесь я проверяю условие
            if node.init is not None:  # здесь я проверяю условие
                self.compile_expr(node.init)  # здесь я выполняю вызов или вычисление
                self.emit("STORE_VAR", self.var_index(node.name))  # здесь я выполняю вызов или вычисление
                self.initialized.add(node.name)  # здесь я выполняю вызов или вычисление

        elif kind == "Присв":  # здесь я проверяю следующее условие
            if node.op == "=":  # здесь я проверяю условие
                self.compile_expr(node.expr)  # здесь я выполняю вызов или вычисление
            else:  # здесь я задаю действия для остальных случаев
                if node.name not in self.initialized:  # здесь я проверяю условие
                    raise CompileError(f"переменная '{node.name}' не объявлена")  # здесь я вызываю исключение при ошибочной ситуации
                self.emit("LOAD_VAR", self.var_index(node.name))  # здесь я выполняю вызов или вычисление
                self.compile_expr(node.expr)  # здесь я выполняю вызов или вычисление
                self.emit("ADD" if node.op == "+=" else "SUB")  # здесь я выполняю вызов или вычисление
            self.emit("STORE_VAR", self.var_index(node.name))  # здесь я выполняю вызов или вычисление
            self.initialized.add(node.name)  # здесь я выполняю вызов или вычисление

        elif kind == "Печать":  # здесь я проверяю следующее условие
            for arg in node.args:  # здесь у меня цикл перебирает элементы
                self.compile_expr(arg)  # здесь я выполняю вызов или вычисление
                self.emit("PRINT")  # здесь я выполняю вызов или вычисление

        elif kind == "Возврат":  # здесь я проверяю следующее условие
            if node.expr is not None:  # здесь я проверяю условие
                self.compile_expr(node.expr)  # здесь я выполняю вызов или вычисление
                self.emit("PRINT")  # здесь я выполняю вызов или вычисление

        elif kind == "Если":  # здесь я проверяю следующее условие
            self.compile_expr(node.cond)  # здесь я выполняю вызов или вычисление
            false_jump = self.emit("JUMP_IF_FALSE")  # здесь я сохраняю значение в переменную false_jump
            for stmt in node.then:  # здесь у меня цикл перебирает элементы
                self.compile_stmt(stmt)  # здесь я выполняю вызов или вычисление

            if node.els is not None:  # здесь я проверяю условие
                end_jump = self.emit("JUMP_FWD")  # здесь я сохраняю значение в переменную end_jump
                self.code[false_jump].arg = len(self.code)  # здесь я выполняю вызов или вычисление
                for stmt in node.els:  # здесь у меня цикл перебирает элементы
                    self.compile_stmt(stmt)  # здесь я выполняю вызов или вычисление
                self.code[end_jump].arg = len(self.code)  # здесь я выполняю вызов или вычисление
            else:  # здесь я задаю действия для остальных случаев
                self.code[false_jump].arg = len(self.code)  # здесь я выполняю вызов или вычисление

        elif kind == "Пока":  # здесь я проверяю следующее условие
            start = len(self.code)  # здесь я сохраняю значение в переменную start
            self.compile_expr(node.cond)  # здесь я выполняю вызов или вычисление
            exit_jump = self.emit("JUMP_IF_FALSE")  # здесь я сохраняю значение в переменную exit_jump
            for stmt in node.body:  # здесь у меня цикл перебирает элементы
                self.compile_stmt(stmt)  # здесь я выполняю вызов или вычисление
            self.emit("LOOP", start)  # здесь я выполняю вызов или вычисление
            self.code[exit_jump].arg = len(self.code)  # здесь я выполняю вызов или вычисление

        elif kind == "Блок":  # здесь я проверяю следующее условие
            for stmt in node.body:  # здесь у меня цикл перебирает элементы
                self.compile_stmt(stmt)  # здесь я выполняю вызов или вычисление

        else:  # здесь я задаю действия для остальных случаев
            raise CompileError(f"неизвестный оператор: {kind}")  # здесь я вызываю исключение при ошибочной ситуации

    def compile_program(self, tree):  # здесь я объявляю функцию compile_program
        for stmt in tree.body:  # здесь у меня цикл перебирает элементы
            self.compile_stmt(stmt)  # здесь я выполняю вызов или вычисление
        self.emit("HALT")  # здесь я выполняю вызов или вычисление
        return self  # здесь я возвращаю результат из функции
