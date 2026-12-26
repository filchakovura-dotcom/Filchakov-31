def disasm(compiler):  # здесь я объявляю функцию disasm
    lines = ["Листинг байткода:"]  # здесь я сохраняю значение в переменную lines
    for index, instr in enumerate(compiler.code):  # здесь у меня цикл перебирает элементы
        arg = "" if instr.arg is None else str(instr.arg)  # здесь я сохраняю значение в переменную arg
        comment = ""  # здесь я сохраняю значение в переменную comment

        if instr.op == "LOAD_CONST":  # здесь я проверяю условие
            comment = f"    ; {compiler.consts[instr.arg]!r}"  # здесь я сохраняю значение в переменную comment
        elif instr.op in ("LOAD_VAR", "STORE_VAR"):  # здесь я проверяю следующее условие
            name = next(  # здесь я сохраняю значение в переменную name
                (name for name, idx in compiler.names.items()  # здесь я выполняю вызов или вычисление
                 if idx == instr.arg),  # здесь я проверяю условие
                "?"  # здесь я продолжаю выполнение этой части программы
            )  # здесь я закрываю многострочную конструкцию
            comment = f"    ; {name}"  # здесь я сохраняю значение в переменную comment

        lines.append(f"{index:03d}  {instr.op:<16} {arg}{comment}")  # здесь я добавляю элемент в список

    return "\n".join(lines)  # здесь я возвращаю результат из функции
