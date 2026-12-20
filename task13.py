prices = (250, 400, 150)

# Try to change the first element (tuples are immutable)
# Error: TypeError: 'tuple' object does not support item assignment
# prices[0] = 300

# Change first price using tuple → list → tuple
prices_list = list(prices)
prices_list[0] = 300
prices = tuple(prices_list)
print(prices)

prices += (500,)
print(prices)

prices_list = list(prices)
prices_list.remove(400)
prices = tuple(prices_list)
print(prices)