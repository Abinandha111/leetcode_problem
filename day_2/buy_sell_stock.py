"""You are given an array prices where prices[i] is the price of a given stock on the ith day.

You want to maximize your profit by choosing a single day to buy one stock and choosing a different day in the future to sell that stock.

Return the maximum profit you can achieve from this transaction. If you cannot achieve any profit, return 0."""


prices = [7,1,5,3,6,8]

min_price = prices[0]
max_profit = 0

for i in range(1, len(prices)):

    profit = prices[i] - min_price

    max_profit = max(max_profit, profit)

    min_price = min(min_price, prices[i])

print(max_profit)

