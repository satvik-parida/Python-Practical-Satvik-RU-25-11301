# Name: Satvik
# Roll Number: RU-25-11301
# Unit: 2 (Collections, Modules & Functions)
# Question Number: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math

history = []   # in-memory log of valid calculations


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def mul(a, b):
    return a * b


def div(a, b):
    return a / b          # may raise ZeroDivisionError


def power(a, b):
    return math.pow(a, b)  # may raise OverflowError / ValueError


def sqrt(a):
    if a < 0:
        raise NegativeSqrtError("Cannot take square root of a negative number.")
    return math.sqrt(a)


def log(a, base=math.e):
    return math.log(a, base)   # ValueError for a <= 0


def sin_deg(a):
    return math.sin(math.radians(a))


def cos_deg(a):
    return math.cos(math.radians(a))


def tan_deg(a):
    return math.tan(math.radians(a))


BINARY = {"+": add, "-": sub, "*": mul, "/": div, "pow": power}
UNARY = {"sqrt": sqrt, "log": log, "sin": sin_deg, "cos": cos_deg, "tan": tan_deg}


def calculate():
    op = input("Operation (+ - * / pow sqrt log sin cos tan): ").strip().lower()
    result = None
    try:
        if op in BINARY:
            a = float(input("First number: "))
            b = float(input("Second number: "))
            result = BINARY[op](a, b)
            expr = f"{a} {op} {b}"
        elif op in UNARY:
            a = float(input("Number: "))
            result = UNARY[op](a)
            expr = f"{op}({a})"
        else:
            raise ValueError(f"Unknown operation '{op}'")
    except ValueError as e:
        print(f"  ValueError: {e}")
    except ZeroDivisionError:
        print("  ZeroDivisionError: cannot divide by zero.")
    except OverflowError:
        print("  OverflowError: result is too large.")
    except NegativeSqrtError as e:
        print(f"  NegativeSqrtError: {e}")
    else:
        print(f"  Result: {result}")
        history.append({"expression": expr, "result": result})
    finally:
        print(f"  [audit] valid calculations so far: {len(history)}")


def show_history():
    if not history:
        print("  No history yet.")
    for i, h in enumerate(history, 1):
        print(f"  {i}. {h['expression']} = {h['result']}")


def main():
    while True:
        print("\n1. Calculate  2. History  0. Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            calculate()
        elif ch == "2":
            show_history()
        elif ch == "0":
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
