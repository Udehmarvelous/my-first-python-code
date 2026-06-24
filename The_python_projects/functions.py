# ── Basic Function ──


def greet(name):
    """Say hello to a person by name."""
    return f"Hello, {name}! Welcome to WINET!"


message = greet("Marvelous")
print(message)

# ── Multiple Parameters ──


def calculate_bmi(weight_kg, height_m):
    """Calculate Body Mass Index."""
    bmi = weight_kg / (height_m**2)
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal weight"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"
    return bmi, category


bmi_value, bmi_cat = calculate_bmi(70, 1.75)
print(f"BMI: {bmi_value:.1f} — {bmi_cat}")


def power(base, exponent=2):
    """Raise base to exponent (default: squared)."""
    return base**exponent


print(power(4))
print(power(3, 3))

say_hi = greet
print(say_hi("Marvel"))
