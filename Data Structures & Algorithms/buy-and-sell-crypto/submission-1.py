class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        lowest = prices[0]

        for R in range(len(prices)):
            while prices[R] < lowest:
                lowest = prices[R]
            res = max(res, prices[R] - lowest)
        return res