items = ["pen", "pencil", "eraser", "pen", "ruler", "sharpener"]

# Remove the first occurrence of "pen"
items.remove("pen")
print(items)

# Pop the item at index 2
popped_item = items.pop(2)
print(popped_item, items)

# Pop the last item
popped_item = items.pop()
print(popped_item, items)

# Delete the item at index 0
del items[0]
print(items)

# Clear the list
items.clear()
print(items, len(items))