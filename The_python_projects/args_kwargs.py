def add_all(*numbers):
    """Add any number of numbers."""
    return sum(numbers)


print(add_all(1, 2, 3))
print(add_all(10, 20, 30, 40))
print(add_all(5))


def create_profile(**details):
    """Creat a user profile from keyword args."""
    profile = ""
    for key, value in details.items():
        profile += f" {key.title()}: {value}"
    return profile


print(create_profile(name="Marvelous", city="Lagos", skill="Python", level="Beginner"))


def full_example(required, *args, default=10, **kwargs):
    print(f"Required: {required}")
    print(f"Extra args: {args}")
    print(f"Default: {default}")
    print(f"kwargs: {kwargs}")


full_example("hello", 1, 2, 3, default=99, x="A", y="B")

nums = [4, 5, 6]
print(add_all(*nums))
