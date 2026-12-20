a = [1, 2, 3]
b = [4, 5]

c = a + b
print(c, a)

a.extend(b)
print(a)

# Difference:
# a + b creates a new list without changing the original list a.
# a.extend(b) adds elements of b to the original list a.