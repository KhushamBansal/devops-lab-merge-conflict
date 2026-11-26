"""Smart Calculator - a small command-line calculator.

Usage:
    python3 calculator.py 12 / 4
    python3 calculator.py            # interactive mode
"""
import sys


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(a, b):
    return a ** b


def modulo(a, b):
    if b == 0:
        raise ValueError("Cannot take modulo by zero")
    return a % b


OPERATIONS = {"+": add, "-": subtract, "*": multiply, "/": divide, "^": power, "%": modulo}


def calculate(a, op, b):
    if op not in OPERATIONS:
        raise ValueError(f"Unsupported operator '{op}'. Use one of: {' '.join(OPERATIONS)}")
    result = OPERATIONS[op](float(a), float(b))
    return int(result) if float(result).is_integer() else round(result, 6)


def main(argv):
    if len(argv) == 3:
        print(calculate(*argv))
        return
    print("Smart Calculator (type 'q' to quit)")
    while True:
        line = input("> ").strip()
        if line.lower() in ("q", "quit", "exit"):
            break
        try:
            a, op, b = line.split()
            print(calculate(a, op, b))
        except ValueError as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    main(sys.argv[1:])
