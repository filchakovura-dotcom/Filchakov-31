def disasm(compiler):
    lines = ["Листинг байткода:"]
    for index, instr in enumerate(compiler.code):
        arg = "" if instr.arg is None else str(instr.arg)
        comment = ""

        if instr.op == "LOAD_CONST":
            comment = f"    ; {compiler.consts[instr.arg]!r}"
        elif instr.op in ("LOAD_VAR", "STORE_VAR"):
            name = next(
                (name for name, idx in compiler.names.items()
                 if idx == instr.arg),
                "?"
            )
            comment = f"    ; {name}"

        lines.append(f"{index:03d}  {instr.op:<16} {arg}{comment}")

    return "\n".join(lines)
