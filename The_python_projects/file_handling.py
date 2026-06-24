import os

with open("students.txt", "w") as f:
    f.write("Name, Age, Score ")
    f.write("Emeka Okafor, 22, 88 ")
    f.write("Fatima Bello, 21, 92 ")
    f.write("Tunde Adeyemi, 23, 76 ")
    print("File written!")

with open("students.txt", "r") as f:
    content = f.read()
print(content)

with open("students.txt", "a") as f:
    f.write("Chidi Obi, 24, 91")

with open("students.txt", "r") as f:
    lines = f.readlines()
print(f"Total lines: {len(lines)}")
print(f"First line: {lines[0].strip()}")

if os.path.exists("students.txt"):
    size = os.path.getsize("students.txt")
    print(f"File size: {size} bytes")
    os.remove("students.txt")
    print("File deleted.")
