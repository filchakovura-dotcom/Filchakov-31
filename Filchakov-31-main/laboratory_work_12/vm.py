class VMError(Exception):
    pass


def run(compiler, max_stack=256, output=print):
    if max_stack < 1:
        raise ValueError("Лимит стека должен быть не меньше 1")

    stack = []
    variables = [None] * len(compiler.names)
    code = compiler.code
    ip = 0
    peak_stack = 0

    def push(value):
        nonlocal peak_stack
        if len(stack) >= max_stack:
            raise VMError(
                f"Переполнение стека: лимит {max_stack}, "
                f"попытка добавить элемент №{len(stack) + 1}"
            )
        stack.append(value)
        peak_stack = max(peak_stack, len(stack))

    def pop():
        if not stack:
            raise VMError("Ошибка стека: попытка извлечь значение из пустого стека")
        return stack.pop()

    while ip < len(code):
        instr = code[ip]
        ip += 1
        op, arg = instr.op, instr.arg

        if op == "LOAD_CONST":
            push(compiler.consts[arg])
        elif op == "LOAD_VAR":
            value = variables[arg]
            if value is None:
                raise VMError(f"Чтение неинициализированной переменной с индексом {arg}")
            push(value)
        elif op == "STORE_VAR":
            variables[arg] = pop()
        elif op in ("ADD", "SUB", "MUL", "DIV", "MOD",
                    "EQ", "NE", "LT", "LE", "GT", "GE",
                    "AND", "OR"):
            right = pop()
            left = pop()

            if op == "ADD":
                value = left + right
            elif op == "SUB":
                value = left - right
            elif op == "MUL":
                value = left * right
            elif op == "DIV":
                if right == 0:
                    raise VMError("Деление на ноль")
                value = left / right
            elif op == "MOD":
                if right == 0:
                    raise VMError("Деление на ноль")
                value = left % right
            elif op == "EQ":
                value = left == right
            elif op == "NE":
                value = left != right
            elif op == "LT":
                value = left < right
            elif op == "LE":
                value = left <= right
            elif op == "GT":
                value = left > right
            elif op == "GE":
                value = left >= right
            elif op == "AND":
                value = bool(left) and bool(right)
            else:
                value = bool(left) or bool(right)

            push(value)

        elif op == "UMINUS":
            push(-pop())
        elif op == "NOT":
            push(not pop())
        elif op == "JUMP_IF_FALSE":
            if not pop():
                ip = arg
        elif op in ("JUMP_FWD", "LOOP"):
            ip = arg
        elif op == "PRINT":
            output(pop())
        elif op == "HALT":
            if stack:
                raise VMError(
                    f"Нарушен инвариант стека: после HALT осталось {len(stack)} значений"
                )
            return {"variables": variables, "peak_stack": peak_stack}

        else:
            raise VMError(f"Неизвестная инструкция: {op}")

    if stack:
        raise VMError(
            f"Нарушен инвариант стека: после завершения осталось {len(stack)} значений"
        )

    return {"variables": variables, "peak_stack": peak_stack}
