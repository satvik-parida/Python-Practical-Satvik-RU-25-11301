# Name: Satvik
# Roll Number: RU-25-11301
# Unit: 1 (Python Fundamentals, Strings & Tuples)
# Question Number: 1.1 - Menu-Driven Number Theory & Pattern Suite


def get_int(prompt):
    """Read an integer using explicit type casting; keep asking until valid."""
    while True:
        raw = input(prompt)
        try:
            return int(raw)
        except ValueError:
            print("  Invalid input. Please enter a whole number.")


def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def option_prime():
    n = get_int("Enter a number (>= 2): ")
    if n < 2:
        print("  Number must be at least 2.")
        return
    print(f"  Prime factors of {n}: {prime_factors(n)}")
    print(f"  Is {n} prime? {'Yes' if is_prime(n) else 'No'}")


def option_armstrong_palindrome():
    n = get_int("Enter a non-negative number: ")
    if n < 0:
        print("  Number must be non-negative.")
        return
    digits = str(n)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    print(f"  Armstrong number? {'Yes' if total == n else 'No'}")
    print(f"  Palindrome? {'Yes' if digits == digits[::-1] else 'No'}")


def option_gcd_lcm():
    a = get_int("Enter first number: ")
    b = get_int("Enter second number: ")
    if a == 0 and b == 0:
        print("  GCD/LCM undefined for 0 and 0.")
        return
    x, y = abs(a), abs(b)
    while y:
        x, y = y, x % y          # Euclid's algorithm using % operator
    gcd = x
    lcm = abs(a * b) // gcd
    print(f"  GCD = {gcd}, LCM = {lcm}")


def option_pyramid():
    rows = get_int("Enter number of rows: ")
    if rows <= 0:
        print("  Rows must be positive.")
        return
    for i in range(1, rows + 1):
        line = ""
        for _ in range(rows - i):
            line += "  "
        for j in range(1, i + 1):
            line += f"{j} "
        for j in range(i - 1, 0, -1):
            line += f"{j} "
        print(line)


def option_future():
    pass  # placeholder for a future option


def main():
    while True:
        print("\n===== Number Theory & Pattern Suite =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome check")
        print("3. GCD / LCM")
        print("4. Numeric pyramid pattern")
        print("5. (Coming soon)")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "0":
            print("Goodbye!")
            break
        elif choice not in {"1", "2", "3", "4", "5"}:
            print("  Invalid choice, try again.")
            continue            # re-prompt on invalid choice

        if choice == "1":
            option_prime()
        elif choice == "2":
            option_armstrong_palindrome()
        elif choice == "3":
            option_gcd_lcm()
        elif choice == "4":
            option_pyramid()
        else:
            option_future()
            print("  This option is not available yet.")


if __name__ == "__main__":
    main()
