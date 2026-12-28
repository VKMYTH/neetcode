class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        length = 0
        L = 0
        dupes = set()

        for R in range(len(s)):
            while s[R] in dupes:
                dupes.remove(s[L])
                L += 1
            dupes.add(s[R])
            length = max(length, R - L + 1)
        
        return length