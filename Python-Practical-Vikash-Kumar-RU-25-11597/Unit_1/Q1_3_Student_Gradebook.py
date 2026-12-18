# Name: Vikash Kumar
# Roll Number / ERP: RU-25-11597
# Unit: 1
# Question Number: 1.3


students = []
n = int(input("Enter number of students: "))

for i in range(n):
    print(f"\nStudent {i + 1}")
    roll = input("Roll number: ")
    name = input("Name: ")
    marks = tuple(float(input(f"Marks in subject {j + 1} (out of 100): "))
                  for j in range(4))
    students.append((roll, name, marks))

print("\n--- STUDENT RESULT ---")
results = []
subject_totals = [0, 0, 0, 0]
pass_all = 0

for roll, name, marks in students:
    total = sum(marks)
    percentage = total / 4
    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    if all(mark >= 40 for mark in marks):
        pass_all += 1
    for j in range(4):
        subject_totals[j] += marks[j]

    results.append((name, total, percentage, grade))
    print(f"{roll:<10} {name:<18} Total={total:6.1f} "
          f"Percentage={percentage:5.2f}% Grade={grade}")

if results:
    topper = max(results, key=lambda x: x[2])
    lowest = min(results, key=lambda x: x[2])
    print("\nClass topper:", topper[0], f"({topper[2]:.2f}%)")
    print("Lowest scorer:", lowest[0], f"({lowest[2]:.2f}%)")
    print("Subject-wise averages:",
          tuple(round(total / n, 2) for total in subject_totals))
    print("Students passing all subjects:", pass_all)
    ranked_names = tuple(item[0] for item in
                         sorted(results, key=lambda x: x[2], reverse=True))
    print("Ranked student names:", ranked_names)
else:
    print("No student records entered.")
