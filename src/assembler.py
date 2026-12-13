"""Модуль ассемблера."""


class Assembler:
    """Класс для преобразования инструкций в байт-код."""

    def __init__(self):
        """Инициализация ассемблера."""
        self.opcodes = {
            "MOV": 1,
            "ADD": 2,
            "SUB": 3,
            "JMP": 4
        }

    def assemble(self, instructions: list) -> list:
        """Преобразует список текстовых инструкций в байт-код."""
        bytecode = []
        for instruction in instructions:
            parts = instruction.split()
            if not parts:
                continue
            opcode_name = parts[0]
            if opcode_name in self.opcodes:
                opcode = self.opcodes[opcode_name]
                bytecode.append(opcode)
            else:
                raise ValueError(f"Неизвестная инструкция: {opcode_name}")
        return bytecode