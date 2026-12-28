from collections import deque

class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        threshold_sum = threshold * k
        cur_sum = 0
        result = 0

        L = 0
        for R in range(len(arr)):
            cur_sum += arr[R]
            while R - L + 1 > k:
                cur_sum -= arr[L]
                L += 1
            if R - L + 1 == k and cur_sum >= threshold_sum:
                result += 1

        return result