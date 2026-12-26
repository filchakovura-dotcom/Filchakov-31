from dataclasses import dataclass


@dataclass
class Instruction:
    op: str
    arg: int | None = None


class CompileError(Exception):
    pass


class Compiler:
    def __init__(self):
        self.code = []
        self.consts = []
        self.names = {}
        self.initialized = set()

    def emit(self, op, arg=None):
        self.code.append(Instruction(op, arg))
        return len(self.code) - 1

    def const_index(self, value):
        if value not in self.consts:
            self.consts.append(value)
        return self.consts.index(value)

    def var_index(self, name):
        if name not in self.names:
            self.names[name] = len(self.names)
        return self.names[name]

    def compile_expr(self, node):
        kind = node.kind

        if kind == "Число":
            self.emit("LOAD_CONST", self.const_index(node.value))
        elif kind == "Строка":
            self.emit("LOAD_CONST", self.const_index(node.value))
        elif kind == "Имя":
            if node.name not in self.initialized:
                raise CompileError(f"переменная '{node.name}' не объявлена или не инициализирована")
            self.emit("LOAD_VAR", self.var_index(node.name))
        elif kind == "БинОп":
            self.compile_expr(node.l)
            self.compile_expr(node.r)
            operations = {
                "+": "ADD", "-": "SUB", "*": "MUL", "/": "DIV",
                "==": "EQ", "!=": "NE", "<": "LT", "<=": "LE",
                ">": "GT", ">=": "GE",
                "%": "MOD", "&&": "AND", "||": "OR"
            }
            if node.op not in operations:
                raise CompileError(f"неподдерживаемая операция: {node.op}")
            self.emit(operations[node.op])
        elif kind == "УнОп":
            self.compile_expr(node.operand)
            if node.op == "-":
                self.emit("UMINUS")
            elif node.op == "+":
                pass
            elif node.op == "!":
                self.emit("NOT")
            else:
                raise CompileError(f"неподдерживаемая унарная операция: {node.op}")
        else:
            raise CompileError(f"неизвестный узел выражения: {kind}")

    def compile_stmt(self, node):
        kind = node.kind

        if kind == "Объявл":
            if node.init is not None:
                self.compile_expr(node.init)
                self.emit("STORE_VAR", self.var_index(node.name))
                self.initialized.add(node.name)

        elif kind == "Присв":
            if node.op == "=":
                self.compile_expr(node.expr)
            else:
                if node.name not in self.initialized:
                    raise CompileError(f"переменная '{node.name}' не объявлена")
                self.emit("LOAD_VAR", self.var_index(node.name))
                self.compile_expr(node.expr)
                self.emit("ADD" if node.op == "+=" else "SUB")
            self.emit("STORE_VAR", self.var_index(node.name))
            self.initialized.add(node.name)

        elif kind == "Печать":
            for arg in node.args:
                self.compile_expr(arg)
                self.emit("PRINT")

        elif kind == "Возврат":
            if node.expr is not None:
                self.compile_expr(node.expr)
                self.emit("PRINT")

        elif kind == "Если":
            self.compile_expr(node.cond)
            false_jump = self.emit("JUMP_IF_FALSE")
            for stmt in node.then:
                self.compile_stmt(stmt)

            if node.els is not None:
                end_jump = self.emit("JUMP_FWD")
                self.code[false_jump].arg = len(self.code)
                for stmt in node.els:
                    self.compile_stmt(stmt)
                self.code[end_jump].arg = len(self.code)
            else:
                self.code[false_jump].arg = len(self.code)

        elif kind == "Пока":
            start = len(self.code)
            self.compile_expr(node.cond)
            exit_jump = self.emit("JUMP_IF_FALSE")
            for stmt in node.body:
                self.compile_stmt(stmt)
            self.emit("LOOP", start)
            self.code[exit_jump].arg = len(self.code)

        elif kind == "Блок":
            for stmt in node.body:
                self.compile_stmt(stmt)

        else:
            raise CompileError(f"неизвестный оператор: {kind}")

    def compile_program(self, tree):
        for stmt in tree.body:
            self.compile_stmt(stmt)
        self.emit("HALT")
        return self
