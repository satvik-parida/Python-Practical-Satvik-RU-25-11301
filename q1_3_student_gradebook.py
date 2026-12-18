# Name: Satvik
# Roll Number: RU-25-11301
# Unit: 1 (Python Fundamentals, Strings & Tuples)
# Question Number: 1.3 - Immutable Student Gradebook Analytics

PASS_MARK = 40  # minimum marks per subject (out of 100)


def grade_for(pct):
    if pct >= 90:
        return "A"
    if pct >= 75:
        return "B"
    if pct >= 60:
        return "C"
    if pct >= 40:
        return "D"
    return "F"


def read_students():
    n = int(input("Number of students: "))
    students = ()
    for i in range(n):
        print(f"\nStudent {i + 1}")
        roll = int(input("  Roll no: "))
        name = input("  Name: ").strip()
        marks = tuple(int(input(f"  Marks in subject {k} (0-100): ")) for k in range(1, 5))
        students += ((roll, name, marks),)   # nested tuple of tuples
    return students


def analyse(students):
    results = []
    for roll, name, marks in students:       # tuple unpacking
        m1, m2, m3, m4 = marks
        total = m1 + m2 + m3 + m4
        pct = total / 4
        results.append((roll, name, marks, total, pct, grade_for(pct)))
    return tuple(results)


def main():
    students = read_students()
    results = analyse(students)

    print("\n" + "=" * 62)
    print(f"{'Roll':<6}{'Name':<15}{'Total':>7}{'Pct':>9}{'Grade':>7}")
    print("-" * 62)
    for roll, name, marks, total, pct, grade in results:
        print(f"{roll:<6}{name:<15}{total:>7}{pct:>8.2f}%{grade:>7}")

    topper = max(results, key=lambda r: r[4])
    lowest = min(results, key=lambda r: r[4])
    print(f"\nClass topper : {topper[1]} ({topper[4]:.2f}%)")
    print(f"Lowest scorer: {lowest[1]} ({lowest[4]:.2f}%)")

    print("\nSubject-wise averages:")
    for k in range(4):
        avg = sum(r[2][k] for r in results) / len(results)
        print(f"  Subject {k + 1}: {avg:.2f}")

    passed_all = sum(1 for r in results if all(m >= PASS_MARK for m in r[2]))
    print(f"\nStudents passing all subjects: {passed_all}")

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[4], reverse=True))
    print("Ranking by percentage:")
    for rank, name in enumerate(ranked, start=1):
        print(f"  {rank}. {name}")


if __name__ == "__main__":
    main()
