class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        hold, sold, rest = -prices[0], 0, 0
        for i in range(1, n):
            prev_hold = hold
            hold = max(hold, rest - prices[i])
            prev_sold = sold
            sold = prev_hold + prices[i]
            rest = max(rest, prev_sold)
        
        return max(rest, sold)