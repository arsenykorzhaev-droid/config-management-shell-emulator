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
        self.mem_size = mem_size

    def load_program(self, bytecode):
        """Загружает и декодирует бинарный код."""
        i = 0
        while i < len(bytecode):
            chunk = bytecode[i:i+7]
            combined = int.from_bytes(chunk, byteorder='little')

            a_val = combined & 0xFF
            b_val = (combined >> 8) & 0x3FFF

            if a_val == OP_WRITE_MEM:
                c_val = (combined >> 22) & 0x3F
                d_val = (combined >> 28) & 0x3FFF
            else:
                c_val = (combined >> 22) & 0x3FFF
                d_val = (combined >> 36) & 0x3FFF

            self.instruction_memory.append({
                "A": a_val, "B": b_val,
                "C": c_val, "D": d_val
            })
            i += 7

    def _write(self, addr, value):
        """Безопасная запись в память."""
        if 0 <= addr < self.mem_size:
            self.data_memory[addr] = value

    def _read(self, addr):
        """Безопасное чтение из памяти."""
        if 0 <= addr < self.mem_size:
            return self.data_memory[addr]
        return 0

    def run(self, dump_start, dump_end, dump_path):
        """Основной цикл интерпретатора."""
        pc = 0
        while pc < len(self.instruction_memory):
            cmd = self.instruction_memory[pc]
            a = cmd['A']

            if a == OP_LOAD_CONST:
                self._write(cmd['B'], cmd['C'])

            elif a == OP_READ_MEM:
                self._write(cmd['B'], self._read(cmd['C']))

            elif a == OP_WRITE_MEM:
                base = self._read(cmd['D'])
                addr = base + cmd['C']
                self._write(addr, self._read(cmd['B']))

            elif a == OP_ROTATE_RIGHT:
                val1 = self._read(cmd['D'])
                addr2 = self._read(cmd['B'])
                val2 = self._read(addr2)
                shift = val2 % 32
                if shift == 0:
                    res = val1
                else:
                    res = (
                        (val1 >> shift) |
                        ((val1 << (32 - shift)) & 0xFFFFFFFF)
                    )
                self._write(cmd['C'], res)

            pc += 1

        self.dump_memory(dump_start, dump_end, dump_path)

    def dump_memory(self, start, end, path):
        """Сохраняет дамп памяти в формате CSV."""
        with open(path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["Address", "Value"])
            for addr in range(start, end):
                writer.writerow([addr, self._read(addr)])
        print(f"Дамп сохранен в {path}")