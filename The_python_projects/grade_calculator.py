def get_letter_grade(average):
    """Convert numeric average to letter grade."""
    if average >= 90:
        return "A", 4.0
    elif average >= 80:
        return "B", 3.0
    elif average >= 70:
        return "C", 2.0
    elif average >= 60:
        return "D", 1.0
    else:
        return "F", 0.0


def process_student(name, scores):
    """Process one student's data."""
    valid = [s for s in scores if 0 <= s <= 100]
    if not valid:
        raise ValueError(f"No valid scores for {name}")
    average = sum(valid) / len(valid)
    grade, gpa = get_letter_grade(average)
    return {
        "name": name,
        "scores": valid,
        "average": average,
        "grade": grade,
        "gpa": gpa,
        "passed": grade not in ["F"],
    }


def generate_report(students):
    """Generate and display class report."""
    ranked = sorted(students, key=lambda s: s["average"], reverse=True)
    report = ["=" * 55]
    report.append("      WINET PYTHON UNIVERSITY — GRADE REPORT")
    report.append("=" * 55)
    for i, s in enumerate(ranked, 1):
        status = "✅ PASS" if s["passed"] else "❌ FAIL"
        report.append(
            f"{i:2}. {s['name']:<20} "
            f"Avg:{s['average']:6.1f}  "
            f"Grade:{s['grade']}  "
            f"GPA:{s['gpa']}  {status}"
        )
    averages = [s["average"] for s in students]
    report.append("-" * 55)
    report.append(f"Class Average: {sum(averages)/len(averages):.1f}")
    report.append(f"Highest: {max(averages):.1f}  Lowest: {min(averages):.1f}")
    report.append(f"Pass Rate: {sum(s['passed'] for s in students)}/{len(students)}")
    text = "".join(report)
    print(text)
    with open("grade_report.txt", "w") as f:
        f.write(text)
    print("✅ Report saved to grade_report.txt")


# ── Main Program ──
class_data = [
    ("Emeka Okafor", [88, 92, 85, 90]),
    ("Fatima Bello", [95, 98, 92, 96]),
    ("Tunde Adeyemi", [72, 68, 75, 70]),
    ("Chidi Obi", [45, 50, 42, 55]),
]

students = []
for name, scores in class_data:
    try:
        student = process_student(name, scores)
        students.append(student)
    except ValueError as e:
        print(f"Skipping: {e}")

generate_report(students)
