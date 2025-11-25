prices = [100, 102, 101, 105, 110, 108, 107, 111, 115, 117]

discounts = 10 #10%
final_prices = []

for price in prices:
    final_price = price - (price * discounts / 100)
    final_prices.append(final_price)


print(final_prices)

import numpy as np

prices_np = np.array(prices)
discounts_np = 10 #10%
final_prices_np = prices_np - (prices_np * discounts_np / 100)
print(final_prices_np)