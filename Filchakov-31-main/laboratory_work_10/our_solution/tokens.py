from dataclasses import dataclass  # здесь я подключаю нужный модуль или его часть


@dataclass  # здесь я подключаю автоматическое создание методов класса
class Token:  # здесь я объявляю класс Token
    type: str  # здесь я сохраняю значение в переменную type
    value: str  # здесь я сохраняю значение в переменную value
    line: int  # здесь я сохраняю значение в переменную line
    col: int  # здесь я сохраняю значение в переменную col

    def __repr__(self):  # здесь я объявляю функцию __repr__
        return f"{self.type}({self.value!r}) [{self.line}:{self.col}]"  # здесь я возвращаю результат из функции