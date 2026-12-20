days = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")

# Print length and type
print(len(days), type(days))

# First and last day
print(days[0], days[-1])

# Tuesday to Friday
print(days[1:5])

# Weekend using negative slice
print(days[-2:])

# First three days
print(days[:3])

print("Sat" in days, "Holiday" in days)