import yaml


class Assembler:
    """Класс ассемблера для перевода YAML в промежуточное представление."""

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