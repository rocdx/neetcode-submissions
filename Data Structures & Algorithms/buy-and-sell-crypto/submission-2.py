class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_future_sell = 0
        max_profit = 0

        for i in range(len(prices) - 1, -1, -1):
            price = prices[i]
            if price > max_future_sell:
                max_future_sell = price
            elif max_future_sell - price > max_profit:
                max_profit = max_future_sell - price

        return max_profit
