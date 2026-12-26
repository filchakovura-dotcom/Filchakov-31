from tokens import KW, ID, INT, FLOAT, STR, OP, SEP, EOF
from ast_nodes import (
    Программа, Объявл, Присв, Если, Пока, Печать, Возврат,
    Блок, БинОп, УнОп, Число, Строка, Имя
)

TYPES = {"целое", "цел", "вещ", "вещественное", "строка"}


class ParseError(Exception):
    def __init__(self, msg, tok):
        super().__init__(msg)
        self.msg, self.tok = msg, tok

    def where(self):
        return f"[{self.tok.line}:{self.tok.col}]"

    def __str__(self):
        return f"ParseError {self.where()}: {self.msg}"


class Parser:
    def __init__(self, toks):
        self.toks = toks
        self.pos = 0

    def peek(self, k=0):
        j = self.pos + k
        return self.toks[j] if j < len(self.toks) else self.toks[-1]

    def next(self):
        tok = self.peek()
        if tok.kind != EOF:
            self.pos += 1
        return tok

    def match(self, kind, val=None):
        tok = self.peek()
        if tok.kind == kind and (val is None or tok.value == val):
            self.pos += 1
            return tok
        return None

    def expect(self, kind, val=None):
        tok = self.match(kind, val)
        if tok is None:
            want = val if val is not None else kind
            raise ParseError(
                f"ожидалось {want}, получено {self.peek().value!r}",
                self.peek()
            )
        return tok

    def parse_program(self):
        self.expect(KW, "программа")
        name = self.expect(ID)
        self.expect(SEP, "{")
        body = self.parse_statements()
        self.expect(SEP, "}")
        end = self.peek()
        if end.value != "конец" or end.kind not in (KW, ID):
            raise ParseError("ожидалось 'конец'", end)
        self.next()
        if self.peek().kind != EOF:
            raise ParseError("лишние токены после 'конец'", self.peek())
        return Программа(name=name.value, body=body)

    def parse_statements(self):
        result = []
        while self.peek().kind != EOF and not (
            self.peek().kind == SEP and self.peek().value == "}"
        ):
            old_pos = self.pos
            result.append(self.parse_statement())
            if self.pos == old_pos:
                raise ParseError("парсер не смог продолжить разбор", self.peek())
        return result

    def parse_statement(self):
        tok = self.peek()
        if tok.kind == KW and tok.value == "если":
            return self.parse_if()
        if tok.kind == KW and tok.value == "пока":
            return self.parse_while()
        if tok.kind == KW and tok.value == "печать":
            return self.parse_print()
        if tok.kind == KW and tok.value == "возврат":
            return self.parse_return()
        if tok.kind == SEP and tok.value == "{":
            return self.parse_block()
        if tok.kind == ID:
            if self.peek(1).kind == SEP and self.peek(1).value == ":":
                return self.parse_decl()
            return self.parse_assign()
        raise ParseError(f"неожиданный токен {tok.value!r}", tok)

    def parse_block(self):
        self.expect(SEP, "{")
        body = self.parse_statements()
        self.expect(SEP, "}")
        return Блок(body=body)

    def parse_decl(self):
        name = self.expect(ID)
        self.expect(SEP, ":")
        tok = self.peek()
        if tok.kind != KW or tok.value not in TYPES:
            raise ParseError("ожидался тип", tok)
        self.next()
        init = None
        if self.match(OP, "="):
            init = self.parse_expression()
        self.expect(SEP, ";")
        return Объявл(name=name.value, typ=tok.value, init=init)

    def parse_assign(self):
        name = self.expect(ID)
        tok = self.peek()
        if tok.kind == OP and tok.value in ("=", "+=", "-="):
            self.next()
            expr = self.parse_expression()
            self.expect(SEP, ";")
            return Присв(name=name.value, op=tok.value, expr=expr)
        raise ParseError(
            f"ожидался оператор присваивания, получено {tok.value!r}", tok
        )

    def parse_if(self):
        self.expect(KW, "если")
        cond = self.parse_expression()
        self.expect(SEP, "{")
        then = self.parse_statements()
        self.expect(SEP, "}")
        els = None
        if self.match(KW, "иначе"):
            self.expect(SEP, "{")
            els = self.parse_statements()
            self.expect(SEP, "}")
        return Если(cond=cond, then=then, els=els)

    def parse_while(self):
        self.expect(KW, "пока")
        cond = self.parse_expression()
        self.expect(SEP, "{")
        body = self.parse_statements()
        self.expect(SEP, "}")
        return Пока(cond=cond, body=body)

    def parse_print(self):
        self.expect(KW, "печать")
        args = []
        if self.match(OP, "("):
            if not (self.peek().kind == OP and self.peek().value == ")"):
                args.append(self.parse_expression())
                while self.match(SEP, ","):
                    args.append(self.parse_expression())
            self.expect(OP, ")")
        self.expect(SEP, ";")
        return Печать(args=args)

    def parse_return(self):
        self.expect(KW, "возврат")
        expr = None
        if not (self.peek().kind == SEP and self.peek().value == ";"):
            expr = self.parse_expression()
        self.expect(SEP, ";")
        return Возврат(expr=expr)

    def parse_expression(self):
        return self.parse_or()

    def parse_or(self):
        node = self.parse_and()
        while self.peek().kind == OP and self.peek().value == "||":
            op = self.next().value
            node = БинОп(op=op, l=node, r=self.parse_and())
        return node

    def parse_and(self):
        node = self.parse_cmp()
        while self.peek().kind == OP and self.peek().value == "&&":
            op = self.next().value
            node = БинОп(op=op, l=node, r=self.parse_cmp())
        return node

    def parse_cmp(self):
        node = self.parse_sum()
        while self.peek().kind == OP and self.peek().value in (
            "==", "!=", "<", ">", "<=", ">="
        ):
            op = self.next().value
            node = БинОп(op=op, l=node, r=self.parse_sum())
        return node

    def parse_sum(self):
        node = self.parse_term()
        while self.peek().kind == OP and self.peek().value in ("+", "-"):
            op = self.next().value
            node = БинОп(op=op, l=node, r=self.parse_term())
        return node

    def parse_term(self):
        node = self.parse_unary()
        while self.peek().kind == OP and self.peek().value in ("*", "/", "%"):
            op = self.next().value
            node = БинОп(op=op, l=node, r=self.parse_unary())
        return node

    def parse_unary(self):
        tok = self.peek()
        if tok.kind == OP and tok.value in ("!", "-", "+"):
            self.next()
            return УнОп(op=tok.value, operand=self.parse_unary())
        return self.parse_primary()

    def parse_primary(self):
        tok = self.peek()
        if tok.kind == INT:
            self.next()
            return Число(value=int(tok.value))
        if tok.kind == FLOAT:
            self.next()
            return Число(value=float(tok.value))
        if tok.kind == STR:
            self.next()
            return Строка(value=tok.value)
        if tok.kind == ID:
            self.next()
            return Имя(name=tok.value)
        if tok.kind == OP and tok.value == "(":
            self.next()
            node = self.parse_expression()
            self.expect(OP, ")")
            return node
        raise ParseError(f"неожиданный токен {tok.value!r}", tok)
