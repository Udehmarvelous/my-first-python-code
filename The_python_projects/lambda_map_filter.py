square = lambda x: x**2
add = lambda x, y: x + y
capitalize_name = lambda name: name.strip().title()

print(square(7))
print(add(3, 4))
print(capitalize_name(" emeka okafor "))

numbers = [
    1,
    2,
    3,
    4,
    5,
    6,
]
square = list(map(lambda x: x**2, numbers))
print(square)

names = [" emeka", "TUNDE ", "fatima "]
cleaned = list(map(str.strip, names))
print(cleaned)


numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(evens)

scores = [45, 78, 32, 90, 65, 55, 88]
passed = list(filter(lambda s: s >= 60, scores))
print(passed)

students = [("Emeka", 85), ("Fatima", 92), ("Tunde", 78)]
by_score = sorted(students, key=lambda s: s[1], reverse=True)
print(by_score)
