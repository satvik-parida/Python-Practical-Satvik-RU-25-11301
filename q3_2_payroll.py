# Name: Satvik
# Roll Number: RU-25-11301
# Unit: 3 (Object-Oriented Programming in Python)
# Question Number: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<14}{self.department:<12}{type(self).__name__:<18}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct=0.20, da_pct=0.10, bonus=0.0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct = hra_pct
        self.da_pct = da_pct
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary * (1 + self.hra_pct + self.da_pct) + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = 1.0 if self.attendance_pct >= 75 else self.attendance_pct / 100
        return self.base_salary * factor


def main():
    staff = [
        FullTimeEmployee(101, "Dr. Mehta", "CSE", 60000, bonus=5000),
        FullTimeEmployee(102, "Prof. Rao", "Maths", 55000, hra_pct=0.25, da_pct=0.12),
        PartTimeEmployee(201, "Anita", "Library", 400, 80),
        PartTimeEmployee(202, "Ravi", "Labs", 500, 60),
        Intern(301, "Sneha", "CSE", 10000, 90),
        Intern(302, "Karan", "Admin", 8000, 60),
    ]
    print("=" * 62)
    print(f"{'MONTHLY PAYROLL REPORT':^62}")
    print("=" * 62)
    print(f"{'ID':<6}{'Name':<14}{'Dept':<12}{'Type':<18}{'Salary':>12}")
    print("-" * 62)
    total = 0
    for emp in staff:                         # polymorphic call
        sal = emp.calculate_salary()
        total += sal
        print(f"{emp.display_info()}{sal:>12.2f}")
    print("-" * 62)
    print(f"{'TOTAL EXPENDITURE':<50}{total:>12.2f}")


if __name__ == "__main__":
    main()
