fruits = {"mango", "banana", "orange", "mango", "banana"}
print(fruits)

votes = [1, 2, 3, 2, 1, 4, 5, 3, 2, 1]
unique_voters = set(votes)
print(unique_voters)

python_devs = {"Alice", "Bob", "Chidi", "Diana"}
js_devs = {"Bob", "Eve", "Chidi", "Frank"}

both = python_devs & js_devs
print("Know both:", both)

all_devs = python_devs | js_devs
print("All devs:", all_devs)

only_python = python_devs - js_devs
print("Only Python:", only_python)

squares = [x**2 for x in range(1, 11)]
print(squares)

even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
print(even_squares)

word = "WINET"
char_positions = {char: i for i, char in enumerate(word)}
print(char_positions)

unique_lengths = {len(f) for f in ["mango", "banana", "fig", "kiwi"]}
print(unique_lengths)
