import argparse
import sys
import os

sys.path.append(os.path.dirname(__file__))
from assembler import Assembler


def main():
    parser = argparse.ArgumentParser(description="УВМ Вариант 12 - Ассемблер")
    parser.add_argument("--input", required=True, help="Путь к YAML файлу")
    parser.add_argument("--output", required=True, help="Путь к бинарному файлу")
    parser.add_argument("--test", action="store_true", help="Режим тестирования")

    args = parser.parse_args()

    asm = Assembler()

    try:
        # 1. Читаем YAML
        program = asm.parse_yaml(args.input)

        # 2. Переводим в промежуточное представление
        intermediate = asm.to_intermediate(program)

        # 3. Выводим результат в режиме тестирования
        if args.test:
            print("Промежуточное представление программы:")
            for cmd in intermediate:
                print(f"{cmd['op'].upper()}: A={cmd['A']}, B={cmd['B']}, "
                      f"C={cmd['C']}, D={cmd['D']}")
            print("\nБайтовый формат (Этап 2):")

        # 4. Генерация машинного кода (Этап 2)
        bytecode = asm.to_machine_code(intermediate, test_mode=args.test)

        # 5. Сохранение в файл и вывод размера
        with open(args.output, "wb") as f:
            f.write(bytecode)

        print(f"Размер бинарного файла: {len(bytecode)} байт.")

    except Exception as e:
        print(f"Ошибка: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()