import csv

# ── Writing CSV ──
students = [
    ["Name", "Age", "Course", "Score"],
    ["Emeka Okafor", 22, "Python", 88],
    ["Fatima Bello", 21, "Python", 95],
    ["Tunde Adeyemi", 23, "Python", 76],
    ["Chidi Obi", 24, "Python", 91],
]

with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(students)
print("CSV file created!")

# ── Reading CSV with csv.reader ──
with open("students.csv", "r") as f:
    reader = csv.reader(f)
    header = next(reader)  # Skip header row
    print(f"Columns: {header}")
    for row in reader:
        name, age, course, score = row
        print(f"{name} scored {score} in {course}")

# ── DictReader — rows as dictionaries ──
with open("students.csv", "r") as f:
    reader = csv.DictReader(f)
    scores = [int(row["Score"]) for row in reader]

print(f"Class Average: {sum(scores)/len(scores):.1f}")
print(f"Highest Score: {max(scores)}")
print(f"Lowest Score: {min(scores)}")
