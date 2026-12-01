import csv


class VirtualMachine:
    def __init__(self, mem_size=1024):
        # Память команд и память данных разделены
        self.instruction_memory = []
        self.data_memory = [0] * mem_size

    def load_program(self, bytecode):
        """Загружает и декодирует бинарный код."""
        i = 0
        while i < len(bytecode):
            # Читаем 7 байт
            chunk = bytecode[i:i + 7]
            combined = int.from_bytes(chunk, byteorder='little')

            # Распаковываем биты согласно спецификации
            a_val = combined & 0xFF  # биты 0-7
            b_val = (combined >> 8) & 0x3FFF  # биты 8-21
            c_val = (combined >> 22) & 0x3FFF  # биты 22-35
            d_val = (combined >> 36) & 0x3FFF  # биты 36-49

            self.instruction_memory.append({
                "A": a_val, "B": b_val, "C": c_val, "D": d_val
            })
            i += 7

    def run(self, dump_start, dump_end, dump_path):
        """Основной цикл интерпретатора."""
        pc = 0
        while pc < len(self.instruction_memory):
            cmd = self.instruction_memory[pc]

            # Выполнение команд согласно Варианту 12
            if cmd['A'] == 141:  # load_const
                # Результат: значение C в память по адресу B
                self.data_memory[cmd['B']] = cmd['C']

            elif cmd['A'] == 86:  # read_mem
                # Операнд: значение по адресу C. Результат: в память по адресу B
                self.data_memory[cmd['B']] = self.data_memory[cmd['C']]

            elif cmd['A'] == 82:  # write_mem
                # Операнд: значение по адресу B.
                # Результат: в память по адресу (значение по адресу D + смещение C)
                addr = self.data_memory[cmd['D']] + cmd['C']
                self.data_memory[addr] = self.data_memory[cmd['B']]

            elif cmd['A'] == 108:  # rotate_right
                # Первый операнд: значение по адресу D
                # Второй операнд: значение по адресу (значение по адресу B)
                # Результат: в память по адресу C
                val1 = self.data_memory[cmd['D']]
                addr2 = self.data_memory[cmd['B']]
                val2 = self.data_memory[addr2]

                # Побитовый циклический сдвиг вправо (val1 на val2 бит)
                shift = val2 % 32
                if shift == 0:
                    res = val1
                else:
                    res = (val1 >> shift) | ((val1 << (32 - shift)) & 0xFFFFFFFF)

                self.data_memory[cmd['C']] = res

            pc += 1

        self.dump_memory(dump_start, dump_end, dump_path)

    def dump_memory(self, start, end, path):
        """Дамп в формате CSV (требование этапа 3)."""
        with open(path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["Address", "Value"])
            for addr in range(start, end):
                writer.writerow([addr, self.data_memory[addr]])
        print(f"Дамп памяти сохранен в {path}")