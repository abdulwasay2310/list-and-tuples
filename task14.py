# Unpack point into x and y
point = (3, 7)
x, y = point
print(x, y)

# Unpack info into name, age and rest
info = ("Ayesha", 21, "Lahore", "BSCS", 3.6)
name, age, *rest = info
print(name, age, rest)

# Unpack tuple into first, middle and last
numbers = (1, 2, 3, 4, 5, 6)
first, *middle, last = numbers
print(first, middle, last)