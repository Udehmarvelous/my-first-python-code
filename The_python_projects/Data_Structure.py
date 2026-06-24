fruits = ["mango", "pineapple", "banana", "guava"]
numbers = [4, 7, 1, 9, 3, 6]
mixed = ["Alice", 25, True, 3.14]
empty = []

print(fruits[0])
print(fruits[-1])
print(fruits[1:3])
fruits.append("pawpaw")
fruits.insert(1, "orange")
fruits.append("banana")
popped = fruits.pop()
print(fruits)

numbers.sort()
print(numbers)
numbers.sort(reverse=True)
print(numbers)

squares = [x**2 for x in range(1, 6)]
print(squares)

evens = [x for x in range(20) if x % 2 == 0]
print(evens)

print(len(fruits))
print(sum(numbers))
print(max(numbers))
print(min(numbers))
