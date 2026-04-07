import csv

students = []

with open("students_grades.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if int(row["grade"]) > 80:
            students.append({
                "name": row["name"],
                "grade": int(row["grade"])
            })

print("Students who scored above 80:")

for student in sorted(students, key=lambda s: s["name"]):
    print(f"{student['name']}: {student['grade']}")