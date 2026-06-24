student = {
    "name": "Emeka Okafor",
    "age": 22,
    "city": "Abuja",
    "enrolled": True,
    "courses": ["Python", "Data science"],
}

print(student["name"])
print(student.get("age"))
print(student.get("gpa", 0.0))

student["age"] = 23
student["gpa"] = 4.5
del student["enrolled"]

for key, value in student.items():
    print(f" {key}: {value}")

squares = {x: x**2 for x in range(1, 6)}
print(squares)

school = {
    "WINET Python University": {
        "location": "Nigeria",
        "students": 500,
        "language": "Python",
    }
}
print(school["WINET Python University"]["students"])

print("name" in student)
print("salary" in student)
