import argparse
import sys
import os

sys.path.append(os.path.dirname(__file__))
from assembler import Assembler


def main():
    """Главная функция для запуска ассемблера."""
    parser = argparse.ArgumentParser(description="УВМ Вариант 12")

    parser.add_argument(
        "--input",
        required=True,
        help="Путь к YAML файлу"
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Путь к бинарному файлу"
    )
    parser.add_argument(
        "--test",
        action="store_true",
        help="Режим тестирования"
    )

    args = parser.parse_args()

    asm = Assembler()

    try:
        program = asm.parse_yaml(args.input)
        intermediate = asm.to_intermediate(program)

        if args.test:
            print("Промежуточное представление программы:")
            for cmd in intermediate:
                print(
                    f"{cmd['op'].upper()}: A={cmd['A']}, "
                    f"B={cmd['B']}, C={cmd['C']}, D={cmd['D']}"
                )
            print("\nБайтовый формат (Этап 2):")

        bytecode = asm.to_machine_code(
            intermediate,
            test_mode=args.test
        )

        with open(args.output, "wb") as f:
            f.write(bytecode)

        print(f"Размер бинарного файла: {len(bytecode)} байт.")

    except Exception as e:
        print(f"Ошибка: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()