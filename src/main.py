"""Главный модуль программы."""
import sys
from assembler import Assembler


def read_file(file_path: str) -> list:
    """Читает файл и возвращает список строк."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        print(f"Файл не найден: {file_path}")
        return []


def main():
    """Точка входа в программу."""
    if len(sys.argv) < 2:
        print("Использование: python main.py <файл_с_кодом>")
        return

    file_path = sys.argv[1]

    instructions = read_file(file_path)

    if not instructions:
        return

    assembler = Assembler()

    try:
        bytecode = assembler.assemble(instructions)
        print(f"Успешно собрано {len(bytecode)} байт.")
        print(f"Результат: {bytecode}")
    except ValueError as error:
        print(f"Ошибка сборки: {error}")


if __name__ == "__main__":
    main()