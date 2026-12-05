"""Тестовый скрипт для полного цикла GitHub."""

import sys


def greet(name: str) -> str:
    return f"Привет, {name}! Полный цикл GitHub работает."


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "Sergey"
    print(greet(name))
