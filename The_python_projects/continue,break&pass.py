# ── break — exit loop early ──
print("=== break example ===")
for num in range(1, 11):
    if num == 6:
        print(f"Found 6! Stopping.")
        break
    print(num)

# ── continue — skip current iteration ──
print("=== continue: skip evens ===")
for num in range(1, 11):
    if num % 2 == 0:
        continue  # skip even numbers
    print(num, end=" ")  # 1 3 5 7 9
print()

# ── pass — placeholder ──
for i in range(5):
    if i == 3:
        pass  # TODO: handle this case later
    else:
        print(i, end=" ")
print()

# ── for...else ──
print("=== Searching with for...else ===")
students = ["Amara", "Tunde", "Chidi", "Fatima"]
target = "Chidi"

for student in students:
    if student == target:
        print(f"Found {target}!")
        break
else:
    print(f"{target} not found.")
