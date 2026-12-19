from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        max_profit = 0

        for price in prices:
            if price < min_price:
                min_price = price

            profit = price - min_price

            if profit > max_profit:
                max_profit = profit

        return max_profit


# Test case
prices = [7, 1, 5, 3, 6, 4]

solution = Solution()
result = solution.maxProfit(prices)

print("Maximum Profit:", result)