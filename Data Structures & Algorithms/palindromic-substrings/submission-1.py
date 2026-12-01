class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        count = 0

        def expand(i, j):
            ctr = 0
            while i >= 0 and j < n and s[i] == s[j]:
                ctr += 1
                i -= 1
                j += 1
            return ctr

        for i in range(n):
            count += expand(i, i) + expand(i, i + 1)
        
        return count