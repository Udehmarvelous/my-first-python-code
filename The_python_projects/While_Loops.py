# ── Basic while loop ──
count = 1
while count <= 5:
    print(f"Count: {count}")
    count += 1  # IMPORTANT: must update!
print("Done!")

# ── Input Validation with while ──
while True:
    age = int(input("Enter your age (1-120): "))
    if 1 <= age <= 120:
        print(f"Valid age: {age}")
        break
    else:
        print("Invalid! Try again.")

# ── Guessing Game ──
import random

secret = random.randint(1, 10)
attempts = 0

print("=== Number Guessing Game ===")
while True:
    guess = int(input("Guess (1-10): "))
    attempts += 1
    if guess < secret:
        print("Too low! Try higher.")
    elif guess > secret:
        print("Too high! Try lower.")
    else:
        print(f"Correct! Got it in {attempts} attempt(s)!")
        break
