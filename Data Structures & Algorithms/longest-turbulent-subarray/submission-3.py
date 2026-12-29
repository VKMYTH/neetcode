class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        res = 0
        L = 0

        sign = 0
        for R in range(len(arr)-1):
            if arr[R] < arr[R + 1]:
                if sign == 1:
                    L = R
                sign = 1
            elif arr[R] > arr[R+1]:
                if sign == -1:
                    L = R
                sign = -1
            else:
                L = R+1
                sign = 0

            res = max(res, R - L + 1)
        
        return res + 1