# Name: Satvik
# Roll Number: RU-25-11301
# Unit: 5 (Pandas & Matplotlib)
# Question Number: 5.2 - Multi-Chart Student Performance Report

import matplotlib
matplotlib.use("Agg")   # save to file without needing a display
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
rng = np.random.default_rng(11)
n = 24
df = pd.DataFrame(
    rng.integers(32, 100, size=(n, 5)), columns=subjects,
    index=[f"Student_{i:02d}" for i in range(1, n + 1)],
)
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (5 * 100) * 100


def grade(p):
    return "A" if p >= 80 else "B" if p >= 70 else "C" if p >= 60 else "D" if p >= 50 else "F"


df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean()
grades = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)
grades = grades[grades > 0]   # drop grades nobody received so the pie has no empty slices

print(df.head())
print("\nSubject averages:\n", averages.round(2))
print("\nGrade counts:\n", grades)

colors = ["#4C78A8", "#F58518", "#54A24B", "#B279A2", "#E45756"]

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(averages.index, averages.values, color=colors, label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set_title("Average Marks per Subject")
ax.set_xlabel("Subject")
ax.set_ylabel("Average marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("bar_chart.png", dpi=300)
plt.close(fig)

# (b) Pie chart with exploded top slice
fig, ax = plt.subplots(figsize=(7, 7))
explode = [0.1 if g == grades.idxmax() else 0 for g in grades.index]
wedges, *_ = ax.pie(grades.values, labels=grades.index, autopct="%1.1f%%",
                    explode=explode, startangle=90, shadow=True)
ax.set_title("Grade Distribution")
ax.legend(wedges, [f"Grade {g}" for g in grades.index], title="Grades", loc="best")
fig.tight_layout()
fig.savefig("pie_chart.png", dpi=300)
plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#4C78A8", edgecolor="white", label="Students")
ax.axvline(df["Percentage"].mean(), color="#E45756", linestyle="--", label="Mean")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of students")
ax.grid(True, linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("histogram.png", dpi=300)
plt.close(fig)

print("\nSaved bar_chart.png, pie_chart.png, histogram.png")
