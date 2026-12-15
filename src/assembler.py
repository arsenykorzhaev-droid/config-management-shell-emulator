import yaml


class Assembler:
    """Класс ассемблера для перевода YAML в машинный код."""

    def __init__(self):
        """Инициализация кодов операций для Варианта 12."""
        self.opcodes = {
            "load_const": 141,
            "read_mem": 86,
            "write_mem": 82,
            "rotate_right": 108
        }

    def parse_yaml(self, filepath):
        """Читает программу в формате YAML."""
        with open(filepath, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)

    def to_intermediate(self, program):
        """Преобразует YAML в промежуточное представление."""
        intermediate = []
        for instr in program:
            op = instr.get('op')
            if op not in self.opcodes:
                raise ValueError(f"Неизвестная команда: {op}")

            cmd = {
                "op": op,
                "A": self.opcodes[op],
                "B": instr.get('b', 0),
                "C": instr.get('c', 0),
                "D": instr.get('d', 0)
            }
            intermediate.append(cmd)
        return intermediate

    def to_machine_code(self, intermediate, test_mode=False):
        """Упаковывает промежуточное представление в 7 байт."""
        bytecode = bytearray()

        for cmd in intermediate:
            op = cmd['op']
            a_val = cmd['A']
            b_val = cmd['B']
            c_val = cmd['C']
            d_val = cmd['D']

            if op == "write_mem":
                combined = (
                    a_val |
                    (b_val << 8) |
                    (c_val << 22) |
                    (d_val << 28)
                )
            else:
                combined = (
                    a_val |
                    (b_val << 8) |
                    (c_val << 22) |
                    (d_val << 36)
                )

            packed = combined.to_bytes(7, byteorder='little')
            bytecode.extend(packed)

            if test_mode:
                print(
                    f"{op} (A={a_val}, B={b_val}, "
                    f"C={c_val}, D={d_val}):"
                )
                hex_str = ", ".join([f"0x{b:02X}" for b in packed])
                print(f"{hex_str}")

        return bytecode