import yaml


class Assembler:
    def __init__(self):
        self.opcodes = {
            "load_const": 141,
            "read_mem": 86,
            "write_mem": 82,
            "rotate_right": 108
        }

    def parse_yaml(self, filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)

    def to_intermediate(self, program):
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

    # --- НОВЫЙ МЕТОД ДЛЯ ЭТАПА 2 ---
    def to_machine_code(self, intermediate, test_mode=False):
        bytecode = bytearray()

        for cmd in intermediate:
            a_val = cmd['A']
            b_val = cmd['B']
            c_val = cmd['C']
            d_val = cmd['D']

            # Упаковка битов (A: 0-7, B: 8-21, C: 22-35, D: 36-49)
            combined = a_val | (b_val << 8) | (c_val << 22) | (d_val << 36)

            # Разбиваем на 7 байт (Little Endian)
            packed = combined.to_bytes(7, byteorder='little')
            bytecode.extend(packed)

            if test_mode:
                print(f"{cmd['op']} (A={a_val}, B={b_val}, C={c_val}, D={d_val}):")
                hex_str = ", ".join([f"0x{b:02X}" for b in packed])
                print(f"{hex_str}")

        return bytecode