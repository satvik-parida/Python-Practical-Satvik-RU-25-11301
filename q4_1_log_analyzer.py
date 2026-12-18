# Name: Satvik
# Roll Number: RU-25-11301
# Unit: 4 (File Handling & NumPy)
# Question Number: 4.1 - Multi-File Log Analyzer & Report Generator

import os
import random
import re
from collections import Counter
from datetime import datetime, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(BASE, "server.log")
REPORT = os.path.join(BASE, "report.txt")
AUDIT = os.path.join(BASE, "audit.txt")

MESSAGES = {
    "INFO": ["User login successful", "Request processed in 120ms", "Cache refreshed", "Service started"],
    "WARNING": ["Disk usage above 80 percent", "Slow database query detected", "Retrying connection"],
    "ERROR": ["Database connection failed", "Null pointer in payment module", "Timeout contacting auth service"],
}


def generate_log(lines=24):
    random.seed(7)
    t = datetime(2026, 12, 1, 9, 0, 0)
    with open(LOG, "w") as f:                      # write mode
        for _ in range(lines):
            level = random.choices(["INFO", "WARNING", "ERROR"], weights=[6, 3, 2])[0]
            f.write(f"{t:%Y-%m-%d %H:%M:%S} {level} {random.choice(MESSAGES[level])}\n")
            t += timedelta(seconds=random.randint(20, 400))


def analyse():
    total_lines = total_words = total_chars = 0
    levels = Counter()
    words = Counter()
    with open(LOG, "r") as f:                      # read mode
        for line in f:
            total_lines += 1
            total_chars += len(line)
            tokens = line.split()
            total_words += len(tokens)
            levels[tokens[2]] += 1
            message = " ".join(tokens[3:]).lower()
            words.update(re.findall(r"[a-z]+", message))
    return total_lines, total_words, total_chars, levels, words.most_common(5)


def write_report(stats):
    lines, words, chars, levels, top5 = stats
    with open(REPORT, "w") as f:
        f.write("SERVER LOG REPORT\n" + "=" * 30 + "\n")
        f.write(f"Total lines     : {lines}\n")
        f.write(f"Total words     : {words}\n")
        f.write(f"Total characters: {chars}\n\nSeverity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {lvl:<8}: {levels[lvl]}\n")
        f.write("\nTop 5 words in messages:\n")
        for w, c in top5:
            f.write(f"  {w:<12}{c}\n")


def append_audit():
    with open(AUDIT, "a") as f:                    # append mode
        f.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")


def main():
    generate_log()
    stats = analyse()
    write_report(stats)
    append_audit()
    with open(REPORT) as f:
        print(f.read())
    print("Files written: server.log, report.txt, audit.txt")


if __name__ == "__main__":
    main()
