name = input("Enter your name: ")
age = int(input("Enter your age: "))
gpa = float(input("Enter your GPA: "))

print(f"Wlecome, {name}!")
print(f"You are {age} years old.")
print(f"Your GPA is {gpa:.2f}")

num_str = "42"
num_int = int(num_str)
num_float = float(num_str)

print(type(num_str))
print(type(num_int))
print(num_int + 8)

print("Hello", "Word", sep="-")
print("Loading", end="...")
print(" Done!")
