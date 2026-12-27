class Solution:
    def countBits(self, n: int) -> List[int]:
        res = [0] * (n + 1)
        for i in range(n + 1):
            res[i] = self.countOnes(i)
        return res

    def countOnes(self, x:int) -> int:
        count = 0
        while x:
            count += x & 1
            x >>= 1
        return count