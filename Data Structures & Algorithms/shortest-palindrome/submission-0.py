class Solution:
    def shortestPalindrome(self, s: str) -> str:
        # Optimized via integer comparison instead of string comparison for O(1) instead of O(n) per comparison. Otherwise straightforward actually.
        base = 29
        power = 1
        mod = 10**9 + 7
        prefix = suffix = 0
        last_index = 0

        for i, c in enumerate(s):
            char = ord(c) - ord('a') + 1
            prefix = (prefix * base + char) % mod
            suffix = (suffix + char * power) % mod
            power = (power * base) % mod

            if prefix == suffix:
                last_index = i
        
        return s[last_index + 1 :][::-1] + s