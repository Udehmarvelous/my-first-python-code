a, b = 10, 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a**b)

print(10 == 10)
print(10 != 5)
print(7 > 3)
print(2 >= 2)

age = 20
has_id = True

can_enter = age >= 18 and has_id
print(can_enter)

is_student = age < 25 or has_id
print(is_student)

number = 42
if number % 2 == 0:
    print(f"{number} is Even")
else:
    print(f"{number} is Odd")
