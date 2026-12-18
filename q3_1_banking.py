# Name: Satvik
# Roll Number: RU-25-11301
# Unit: 3 (Object-Oriented Programming in Python)
# Question Number: 3.1 - Multi-Account Banking Application

import re


class BankAccount:
    total_accounts = 0        # class variable
    interest_rate = 4.0       # class variable (% per annum)
    OVERDRAFT_LIMIT = 0.0     # no overdraft: balance can never go below this

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be 8-12 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number      # protected
        self.holder = holder
        self.__balance = opening_balance           # private
        self.history = []
        BankAccount.total_accounts += 1
        self.history.append(("OPEN", opening_balance))

    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self.history.append(("DEPOSIT", amount))

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if self.__balance - amount < self.OVERDRAFT_LIMIT:
            raise ValueError(f"Insufficient funds (balance {self.__balance:.2f}).")
        self.__balance -= amount
        self.history.append(("WITHDRAW", amount))

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] = ("TRANSFER OUT -> " + other.account_number, amount)
        other.history[-1] = ("TRANSFER IN <- " + self.account_number, amount)

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(number):
        return bool(re.fullmatch(r"\d{8,12}", str(number)))

    def __str__(self):
        return f"[{self.account_number}] {self.holder}: Rs {self.__balance:.2f}"


accounts = {}


def find(prompt):
    num = input(prompt).strip()
    if num not in accounts:
        print("  Account not found.")
        return None
    return accounts[num]


def amount_input():
    return float(input("Amount: "))


def main():
    while True:
        print("\n1.Open  2.Deposit  3.Withdraw  4.Transfer  5.Statement  6.Set rate  7.List  0.Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                num = input("Account number (8-12 digits): ").strip()
                name = input("Holder name: ").strip()
                bal = float(input("Opening balance: "))
                accounts[num] = BankAccount(num, name, bal)
                print("  Account created.")
            elif ch == "2":
                acc = find("Account number: ")
                if acc:
                    acc.deposit(amount_input())
                    print("  Done.", acc)
            elif ch == "3":
                acc = find("Account number: ")
                if acc:
                    acc.withdraw(amount_input())
                    print("  Done.", acc)
            elif ch == "4":
                src = find("From account: ")
                dst = find("To account: ")
                if src and dst:
                    src.transfer(dst, amount_input())
                    print("  Transferred.", src, "|", dst)
            elif ch == "5":
                acc = find("Account number: ")
                if acc:
                    print(acc)
                    for kind, amt in acc.history:
                        print(f"   {kind:<32}{amt:>12.2f}")
            elif ch == "6":
                BankAccount.set_interest_rate(float(input("New rate %: ")))
                print(f"  Interest rate now {BankAccount.interest_rate}%")
            elif ch == "7":
                print(f"  Total accounts: {BankAccount.total_accounts}, rate {BankAccount.interest_rate}%")
                for acc in accounts.values():
                    print("  ", acc)
            elif ch == "0":
                break
            else:
                print("  Invalid choice.")
        except ValueError as e:
            print(f"  Error: {e}")


if __name__ == "__main__":
    main()
