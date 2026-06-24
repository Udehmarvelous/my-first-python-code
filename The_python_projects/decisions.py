score = int(input("Enter your score (0-100): "))

if score >= 90:
    grade = "A"
    message = "Excellent! Outstanding work!"
elif score >= 80:
    grade = "B"
    message = "Great job! Keep it up!"
elif score >= 70:
    grade = "C"
    message = "Good. Room for improvement."
elif score >= 60:
    grade = "D"
    message = "Passed. Study harder."
else:
    grade = "F"
    message = "Failed. Don't give up!"
print(f"Score: {score}/100")
print(f"Grade: {grade}")
print(f"Feedback: {message}")

age = int(input("Enter age: "))
has_ticket = True

if age >= 18:
    if has_ticket:
        print("Welcome to the event!")
    else:
        print("You need a ticket.")
else:
    print("Under 18, access denied.")
