subjects = ["English", "Maths"]

# 1. Append Physics
subjects.append("Physics")
print(subjects)

# 2. Insert Urdu at index 1
subjects.insert(1, "Urdu")
print(subjects)

# 3. Extend with a tuple
subjects.extend(("Chemistry", "Biology"))
print(subjects)

# 4. Extend with a list
subjects.extend(["Computer"])
print(subjects)

# Print the length
print(len(subjects))