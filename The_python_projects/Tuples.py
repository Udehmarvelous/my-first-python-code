coordinates = (6.5244, 3.3792)

rgb_red = (255, 0, 0)
days = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
single = (42,)

print(coordinates[0])
print(days[-1])
print(days[1:4])

lat, lng = coordinates
print(f"Latitude: {lat}, Longitude: {lng}")

r, g, b = rgb_red
print(f"Red={r}, Green={g}, Blue={b}")

numbers = (4, 7, 2, 7, 9, 7, 1)
print(numbers.count(7))
print(numbers.index(9))

try:
    days[0] = "Monday"
except TypeError as e:
    print(f"Error: {e}")

    my_list = [
        1,
        2,
        3,
    ]
my_tuple = tuple(my_list)
back_to_list = list(my_tuple)
print(my_tuple, type(my_tuple))
