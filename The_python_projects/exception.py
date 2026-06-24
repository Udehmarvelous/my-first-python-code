# ── Basic Exception Handling ──
def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Error: Cannot divide by zero!")
        return None
    except TypeError:
        print("Error: Both arguments must be numbers!")
        return None
    else:
        print(f"{a} / {b} = {result}")
        return result
    finally:
        print("divide() function completed.")


divide(10, 2)  # Works fine
divide(10, 0)  # ZeroDivisionError caught
divide("ten", 2)  # TypeError caught


# ── Multiple exceptions in one line ──
def safe_input():
    try:
        value = int(input("Enter a number: "))
        result = 100 / value
        print(f"100 / {value} = {result:.2f}")
    except (ValueError, ZeroDivisionError) as e:
        print(f"Input error: {e}")


# ── Catching any exception ──
try:
    with open("missing_file.txt", "r") as f:
        data = f.read()
except FileNotFoundError:
    print("File not found! Creating default...")
    with open("missing_file.txt", "w") as f:
        f.write("Default content")
    print("Default file created.")
except Exception as e:
    print(f"Unexpected error: {type(e).__name__}: {e}")
