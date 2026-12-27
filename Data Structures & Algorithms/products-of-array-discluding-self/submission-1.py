class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = 1
        zero_cnt = 0
        for n in nums:
            if n != 0:
                prod *= n
            else:
                zero_cnt += 1
        
        result = [0] * len(nums)
        i = 0
        for i, x in enumerate(nums):
            if zero_cnt > 1:
                return result
            elif zero_cnt == 1:
                result[i] = prod if x == 0 else 0
            else:
                result[i] = prod // x

        
        return result
        