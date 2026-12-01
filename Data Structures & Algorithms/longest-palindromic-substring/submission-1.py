class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        best = 0
        best_l, best_r = 0, 0

        def expand(i, j):
            nonlocal best, best_l, best_r
            while i >= 0 and j < n and s[i] == s[j]:
                i -= 1
                j += 1
            length = j - i - 1
            if length > best:
                best = length
                best_l = i + 1
                best_r = j

        for i in range(n):
            expand(i, i)
            expand(i, i + 1)
        
        return s[best_l:best_r]