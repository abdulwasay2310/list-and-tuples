# a1 has no comma, so it is a string.
# a2 has a comma, so it is a tuple.

a1 = ("Pakistan")
a2 = ("Pakistan",)

print(type(a1))
print(type(a2))

# Convert a list into a tuple using tuple()

my_list = ["Ali", "Sara"]
my_tuple = tuple(my_list)

print(my_tuple)
print(type(my_tuple))