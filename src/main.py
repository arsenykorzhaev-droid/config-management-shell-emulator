import argparse
import sys
import os

sys.path.append(os.path.dirname(__file__))
from assembler import Assembler
from interpreter import VirtualMachine


def setup_parser():
    """Настраивает парсер аргументов."""
    parser = argparse.ArgumentParser(description="УВМ Вариант 12")
    sub = parser.add_subparsers(dest="command")

    a = sub.add_parser("asm", help="Ассемблировать")
    a.add_argument("--input", required=True, help="YAML")
    a.add_argument("--output", required=True, help="Бинарник")
    a.add_argument("--test", action="store_true", help="Тест")

    r = sub.add_parser("run", help="Запустить")
    r.add_argument("--input", required=True, help="Бинарник")
    r.add_argument("--dump", required=True, help="CSV дамп")
    r.add_argument("--start", type=int, default=0, help="Начало")
    r.add_argument("--end", type=int, default=25, help="Конец")
    return parser


def do_asm(args):
    """Ассемблирует программу."""
    asm = Assembler()
    program = asm.parse_yaml(args.input)
    intermediate = asm.to_intermediate(program)
    bytecode = asm.to_machine_code(
        intermediate, test_mode=args.test
    )
    with open(args.output, "wb") as f:
        f.write(bytecode)
    print(f"Размер файла: {len(bytecode)} байт.")


def do_run(args):
    """Выполняет программу в интерпретаторе."""
    vm = VirtualMachine()
    with open(args.input, "rb") as f:
        vm.load_program(f.read())
    vm.run(args.start, args.end, args.dump)


def main():
    """Точка входа."""
    parser = setup_parser()
    args = parser.parse_args()
    if args.command == "asm":
        do_asm(args)
    elif args.command == "run":
        do_run(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()