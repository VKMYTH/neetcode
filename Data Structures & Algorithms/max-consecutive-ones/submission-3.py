class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maxbest = 0
        best = 0
        for num in nums:
            if num == 1:
                best += 1
            else:
                maxbest = max(maxbest, best)
                best = 0
                
        return max(best, maxbest)