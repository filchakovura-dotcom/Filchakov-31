from dataclasses import dataclass


@dataclass
class Token:
    type: str
    value: str
    line: int
    col: int

    def __repr__(self):
        return f"{self.type}({self.value!r}) [{self.line}:{self.col}]"