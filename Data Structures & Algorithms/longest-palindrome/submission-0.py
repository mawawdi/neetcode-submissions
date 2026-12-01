class Solution:
    def longestPalindrome(self, s: str) -> int:
        freq = defaultdict(int)
        result = 0

        for ch in s:
            freq[ch] += 1
            if freq[ch] % 2 == 0:
                result += 2

        for f in freq.values():
            if f % 2 == 1:
                result += 1
                break
        
        return result