import argparse
import sys
import os

sys.path.append(os.path.dirname(__file__))
from assembler import Assembler
from interpreter import VirtualMachine


def setup_parser():
    """Настраивает и возвращает парсер аргументов."""
    parser = argparse.ArgumentParser(description="УВМ Вариант 12")
    subparsers = parser.add_subparsers(dest="command")

    asm_parser = subparsers.add_parser("asm", help="Ассемблировать")
    asm_parser.add_argument(
        "--input", required=True, help="Путь к YAML"
    )
    asm_parser.add_argument(
        "--output", required=True, help="Путь к бинарнику"
    )
    asm_parser.add_argument(
        "--test", action="store_true", help="Режим теста"
    )

    run_parser = subparsers.add_parser("run", help="Запустить")
    run_parser.add_argument(
        "--input", required=True, help="Путь к бинарнику"
    )
    run_parser.add_argument(
        "--dump", required=True, help="Путь к CSV"
    )
    run_parser.add_argument(
        "--start", type=int, default=0, help="Начало"
    )
    run_parser.add_argument(
        "--end", type=int, default=20, help="Конец"
    )

    return parser


def main():
    """Главная функция для запуска ассемблера и интерпретатора."""
    parser = setup_parser()
    args = parser.parse_args()

    if args.command == "asm":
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

    elif args.command == "run":
        vm = VirtualMachine()
        with open(args.input, "rb") as f:
            bytecode = f.read()
        vm.load_program(bytecode)
        vm.run(args.start, args.end, args.dump)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()