# Kiryana stock
stock = ["rice", "sugar", "flour"]
rates = (180, 160, 120)

# Add oil to stock and 550 to rates
stock.append("oil")
rates = rates + (550,)

print(stock, rates, len(stock) == len(rates))

# find highest and lowest rate without changing original tuple
sorted_rates = sorted(list(rates))

print(sorted_rates[-1], sorted_rates[0])

# Print stock alphabetically without changing original list
sorted_stock = sorted(stock)

print(sorted_stock, stock)