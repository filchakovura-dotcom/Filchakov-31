class Node:  # здесь я объявляю класс Node
    def __init__(self, kind=None, **attrs):  # здесь я объявляю функцию __init__
        self.kind = kind if kind is not None else self.__class__.__name__  # здесь я продолжаю выполнение этой части программы
        for key, value in attrs.items():  # здесь у меня цикл перебирает элементы
            setattr(self, key, value)  # здесь я выполняю вызов или вычисление


class Программа(Node): pass  # здесь я объявляю класс Программа
class Объявл(Node): pass  # здесь я объявляю класс Объявл
class Присв(Node): pass  # здесь я объявляю класс Присв
class Если(Node): pass  # здесь я объявляю класс Если
class Пока(Node): pass  # здесь я объявляю класс Пока
class Печать(Node): pass  # здесь я объявляю класс Печать
class Возврат(Node): pass  # здесь я объявляю класс Возврат
class Блок(Node): pass  # здесь я объявляю класс Блок
class БинОп(Node): pass  # здесь я объявляю класс БинОп
class УнОп(Node): pass  # здесь я объявляю класс УнОп
class Число(Node): pass  # здесь я объявляю класс Число
class Строка(Node): pass  # здесь я объявляю класс Строка
class Имя(Node): pass  # здесь я объявляю класс Имя
