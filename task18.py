record = ("BSCS-07", "Bilal", (78, 85, 90))

# Unpack the tuple
roll, name, marks = record

# Convert marks tuple into a list and add a new mark
marks = list(marks)
marks.append(88)

# Sort marks from high to low
marks.sort(reverse=True)

# Print the results
print(roll, name, marks, max(marks), len(marks))