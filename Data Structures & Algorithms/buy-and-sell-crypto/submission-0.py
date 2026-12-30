class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res = 0
        L = 0

        for R in range(len(prices)):
            while prices[L] > prices[R]:
                L += 1
            res = max(res, prices[R] - prices[L])
        return res