import argparse
import sys
import os

sys.path.append(os.path.dirname(__file__))
from assembler import Assembler


def parse_args():
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(description="УВМ Вариант 12")
    parser.add_argument(
        "--input", required=True, help="Путь к YAML"
    )
    parser.add_argument(
        "--output", required=True, help="Путь к бинарнику"
    )
    parser.add_argument(
        "--test", action="store_true", help="Режим теста"
    )
    return parser.parse_args()


def run_assembler(args):
    """Выполняет ассемблирование и генерацию машинного кода."""
    asm = Assembler()
    program = asm.parse_yaml(args.input)
    intermediate = asm.to_intermediate(program)

    if args.test:
        print("Промежуточное представление программы:")
        for cmd in intermediate:
            print(
                f"{cmd['op'].upper()}: A={cmd['A']}, "
                f"B={cmd['B']}, C={cmd['C']}, D={cmd['D']}"
            )
        print("\nБайтовый формат:")

    bytecode = asm.to_machine_code(
        intermediate, test_mode=args.test
    )

    with open(args.output, "wb") as f:
        f.write(bytecode)

    print(f"Размер файла: {len(bytecode)} байт.")


def main():
    """Главная функция для запуска ассемблера."""
    args = parse_args()
    try:
        run_assembler(args)
    except Exception as e:
        print(f"Ошибка: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()