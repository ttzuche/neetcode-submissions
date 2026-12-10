class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # Rmb to choose a day to buy and another day to sell. 
        max_profit = 0
        n = len(prices)
        DP = [0] * n
        min_stock_price = prices[0]
        for i in range(1, n):
            DP[i] = max(DP[i - 1], prices[i] - min_stock_price)
            min_stock_price = min(min_stock_price, prices[i])
        
        return DP[n - 1]