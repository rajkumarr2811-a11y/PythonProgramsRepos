# Calculate Final Prices After Discount

prices = [100, 250, 75]
discount = 10  # percentage
final_prices = []

for p in prices:
    discounted = p - (p * discount / 100)
    final_prices.append(discounted)

print("Final Prices =", final_prices)