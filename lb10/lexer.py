from tokens import Token

KEYWORDS = {

    "если", "иначе", "пока", "возврат",

    "функция", "истина", "ложь", "программа"

}

SINGLE = set("+-*/%=<>!(){}[],;.:")

DOUBLE = {"==", "!=", "<=", ">=", "+=", "-=", "&&", "||", "++"}

class LexError(Exception):

    def __init__(self, message, line, col):

        super().__init__(message)

        self.line = line

        self.col = col

class Lexer:

    def __init__(self, source):

        self.src = source

        self.pos = 0

        self.line = 1

        self.col = 1

    def peek(self, offset=0):

        index = self.pos + offset

        if index < len(self.src):

            return self.src[index]

        return ""

    def advance(self):

        ch = self.src[self.pos]

        self.pos += 1

        if ch == "\n":

            self.line += 1

            self.col = 1

        else:

            self.col += 1

        return ch

    def tokenize(self):

        tokens = []

        while self.pos < len(self.src):

            ch = self.peek()

            if ch.isspace():

                self.advance()

            elif ch == "/" and self.peek(1) == "/":

                self.skip_line_comment()

            elif ch == "/" and self.peek(1) == "*":

                self.skip_block_comment()

            elif ch == '"':

                if self.peek(1) == '"' and self.peek(2) == '"':

                    tokens.append(self.read_triple_string())

                else:

                    tokens.append(self.read_string())

            elif ch.isdigit() or (

                    ch == "." and self.peek(1).isdigit()

            ):

                tokens.append(self.read_number())

            elif ch.isalpha() or ch == "_":

                tokens.append(self.read_identifier())

            elif ch in SINGLE:

                tokens.append(self.read_operator())

            else:

                raise LexError(

                    f"Недопустимый символ: {ch!r}",

                    self.line,

                    self.col

                )

        tokens.append(Token("EOF", "", self.line, self.col))

        return tokens

    def skip_line_comment(self):

        while self.peek() not in ("", "\n"):
            self.advance()

    def skip_block_comment(self):

        line, col = self.line, self.col

        self.advance()

        self.advance()

        while self.peek():

            if self.peek() == "*" and self.peek(1) == "/":
                self.advance()

                self.advance()

                return

            self.advance()

        raise LexError("Незакрытый комментарий", line, col)

    def read_operator(self):

        line, col = self.line, self.col

        first = self.advance()

        pair = first + self.peek()

        if pair in DOUBLE:
            self.advance()

            return Token("OP", pair, line, col)

        if first in "(){}[],;.":
            return Token("SEP", first, line, col)

        return Token("OP", first, line, col)

    def read_number(self):

        line, col = self.line, self.col

        start = self.pos

        if self.peek() == "0" and self.peek(1) in ("x", "X", "b", "B"):

            prefix = self.advance() + self.advance()

            digits = (

                "0123456789abcdefABCDEF"

                if prefix.lower() == "0x"

                else "01"

            )

            if not self.peek() or self.peek() not in digits:
                raise LexError("Некорректное число", line, col)

            while self.peek() and self.peek() in digits:
                self.advance()

        else:

            while self.peek().isdigit():
                self.advance()

            if self.peek() == "." and self.peek(1).isdigit():

                self.advance()

                while self.peek().isdigit():
                    self.advance()

            if self.peek() in ("e", "E"):

                self.advance()

                if self.peek() in ("+", "-"):
                    self.advance()

                if not self.peek().isdigit():
                    raise LexError("Некорректная экспонента", line, col)

                while self.peek().isdigit():
                    self.advance()

        value = self.src[start:self.pos]

        token_type = (

            "FLOAT" if any(c in value for c in ".eE") else "INT"

        )

        return Token(token_type, value, line, col)

    def read_identifier(self):

        line, col = self.line, self.col

        start = self.pos

        while self.peek() and (

                self.peek().isalnum() or self.peek() == "_"

        ):
            self.advance()

        value = self.src[start:self.pos]

        token_type = "KW" if value in KEYWORDS else "ID"

        return Token(token_type, value, line, col)

    def read_string(self):

        line, col = self.line, self.col

        self.advance()

        result = []

        escapes = {

            "n": "\n",

            "t": "\t",

            '"': '"',

            "\\": "\\"

        }

        while True:

            ch = self.peek()

            if ch == "":
                raise LexError("Незакрытая строка", line, col)

            if ch == "\n":
                raise LexError(

                    "Перенос строки в обычной строке",

                    self.line,

                    self.col

                )

            if ch == '"':
                self.advance()

                return Token("STR", "".join(result), line, col)

            if ch == "\\":

                self.advance()

                esc = self.peek()

                if esc not in escapes:
                    raise LexError(

                        "Неизвестная escape-последовательность",

                        self.line,

                        self.col

                    )

                result.append(escapes[esc])

                self.advance()

            else:

                result.append(self.advance())

    def read_triple_string(self):

        line, col = self.line, self.col

        self.advance()

        self.advance()

        self.advance()

        result = []

        while True:

            if self.peek() == "":
                raise LexError(

                    "Незакрытая многострочная строка",

                    line,

                    col

                )

            if (

                    self.peek() == '"'

                    and self.peek(1) == '"'

                    and self.peek(2) == '"'

            ):
                self.advance()

                self.advance()

                self.advance()

                return Token("STR", "".join(result), line, col)

            result.append(self.advance())