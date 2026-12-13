import csv

OP_LOAD_CONST = 141
OP_READ_MEM = 86
OP_WRITE_MEM = 82
OP_ROTATE_RIGHT = 108


class VirtualMachine:
    """Виртуальная машина для УВМ."""

    def __init__(self, mem_size=1024):
        """Инициализация памяти."""
        self.instruction_memory = []
        self.data_memory = [0] * mem_size

    def load_program(self, bytecode):
        """Загружает и декодирует бинарный код."""
        i = 0
        while i < len(bytecode):
            chunk = bytecode[i:i + 7]
            combined = int.from_bytes(chunk, byteorder='little')

            a_val = combined & 0xFF
            b_val = (combined >> 8) & 0x3FFF
            c_val = (combined >> 22) & 0x3FFF
            d_val = (combined >> 36) & 0x3FFF

            self.instruction_memory.append({
                "A": a_val, "B": b_val,
                "C": c_val, "D": d_val
            })
            i += 7

    def run(self, dump_start, dump_end, dump_path):
        """Основной цикл интерпретатора."""
        pc = 0
        while pc < len(self.instruction_memory):
            cmd = self.instruction_memory[pc]

            if cmd['A'] == OP_LOAD_CONST:
                self.data_memory[cmd['B']] = cmd['C']

            elif cmd['A'] == OP_READ_MEM:
                self.data_memory[cmd['B']] = (
                    self.data_memory[cmd['C']]
                )

            elif cmd['A'] == OP_WRITE_MEM:
                addr = self.data_memory[cmd['D']] + cmd['C']
                self.data_memory[addr] = (
                    self.data_memory[cmd['B']]
                )

            elif cmd['A'] == OP_ROTATE_RIGHT:
                val1 = self.data_memory[cmd['D']]
                addr2 = self.data_memory[cmd['B']]
                val2 = self.data_memory[addr2]

                shift = val2 % 32
                if shift == 0:
                    res = val1
                else:
                    res = (
                            (val1 >> shift) |
                            ((val1 << (32 - shift)) & 0xFFFFFFFF)
                    )

                self.data_memory[cmd['C']] = res

            pc += 1

        self.dump_memory(dump_start, dump_end, dump_path)

    def dump_memory(self, start, end, path):
        """Сохраняет дамп памяти в формате CSV."""
        with open(path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["Address", "Value"])
            for addr in range(start, end):
                writer.writerow([addr, self.data_memory[addr]])
        print(f"Дамп сохранен в {path}")