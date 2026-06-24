import math
import random
from datetime import datetime, date, timedelta

print(math.sqrt(144))
print(math.pi)
print(math.ceil(4.2))
print(math.floor(4.9))
print(math.factorial(5))
print(math.log(1000, 10))

print(random.randint(1, 100))
print(random.random())
print(random.choice(["red", "blue", "green"]))
cards = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "j", "Q", "k"]
random.shuffle(cards)
print(cards[:5])
sample = random.sample(range(1, 50), 6)
print(f"Lottery numbers: {sorted(sample)}")

now = datetime.now()
print(f"Now: {now}")
print(f"Year: {now.year}, Month: {now.month}, Day: {now.day},")
print(f"Formatted: {now.strftime('%d %B %Y, %I:%M %p')}")

today = date.today()
birthday = date(1995, 8, 15)
age_days = (today - birthday).days
print(f"Days since birthday: {age_days:,}")

future = today + timedelta(days=30)
print(f"30 days from now: {future}")
