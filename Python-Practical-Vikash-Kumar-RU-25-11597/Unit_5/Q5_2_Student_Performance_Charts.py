# Name: Vikash Kumar
# Roll Number / ERP: RU-25-11597
# Unit: 5
# Question Number: 5.2


import pandas as pd
import matplotlib.pyplot as plt

data = [
    ["Aman", 85, 78, 92, 88, 81],
    ["Riya", 90, 86, 84, 91, 89],
    ["Karan", 55, 62, 58, 60, 57],
    ["Neha", 95, 92, 96, 94, 93],
    ["Rahul", 72, 75, 70, 68, 74],
    ["Priya", 88, 90, 87, 85, 91],
    ["Vikash", 82, 79, 88, 84, 86],
    ["Ankit", 45, 50, 48, 52, 46],
    ["Pooja", 76, 82, 80, 78, 84],
    ["Deepak", 67, 65, 70, 72, 69],
    ["Sneha", 91, 89, 94, 90, 92],
    ["Arjun", 38, 42, 35, 40, 39],
    ["Meera", 80, 83, 78, 85, 82],
    ["Rohit", 60, 58, 64, 62, 61],
    ["Simran", 87, 85, 89, 90, 88],
    ["Mohit", 73, 70, 75, 78, 72],
    ["Ayesha", 96, 94, 92, 97, 95],
    ["Nikhil", 52, 55, 50, 48, 54],
    ["Kavya", 84, 88, 86, 82, 87],
    ["Sahil", 69, 72, 68, 70, 66]
]
subjects = ["Python", "Maths", "English", "Computer", "Statistics"]
df = pd.DataFrame(data, columns=["Name"] + subjects)
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)

def grade(p):
    if p >= 90: return "A"
    if p >= 75: return "B"
    if p >= 60: return "C"
    if p >= 40: return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(grade)
averages = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)

print("Subject averages:\n", averages)
print("\nStudent results:\n", df.to_string(index=False))
print("\nGrade distribution:\n", grade_counts)

# 1. Grouped/colored bar chart of average marks with value labels.
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(averages.index, averages.values, label="Average marks")
ax.bar_label(bars, fmt="%.1f")
ax.set_title("Average Marks per Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 110)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("subject_averages.png", dpi=300)
plt.close(fig)

# 2. Pie chart of grade distribution with the largest slice exploded.
fig, ax = plt.subplots(figsize=(7, 7))
explode = [0.1 if count == grade_counts.max() and count > 0 else 0
           for count in grade_counts]
ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
       explode=explode, startangle=90)
ax.set_title("Student Grade Distribution")
ax.legend(grade_counts.index, title="Grades")
fig.tight_layout()
fig.savefig("grade_distribution.png", dpi=300)
plt.close(fig)

# 3. Histogram of overall percentages.
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("percentage_histogram.png", dpi=300)
plt.close(fig)

df.to_csv("student_performance.csv", index=False)
print("\nSaved: subject_averages.png, grade_distribution.png, "
      "percentage_histogram.png, student_performance.csv")
