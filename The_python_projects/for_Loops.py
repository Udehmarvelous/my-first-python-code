fruits = ["mango", "pineapple", "banana", "papaya"]
for fruit in fruits:
    print(f"I love {fruit}!")
print("Counting:")
for i in range(1, 6):
    print(f"  Number: {i}")
print("Fruits with index:")
for index, fruit in enumerate(fruits):
    print(f"  {index}: {fruit}")


name = "PYTHON"
for char in name:
    print(char, end=" ")
print()
numbers = [10, 25, 8, 42, 5]
total = 0
for num in numbers:
    total += num
print(f"Sum: {total}")
print(f"Average: {total / len(numbers):.1f}")
n = 5
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")
