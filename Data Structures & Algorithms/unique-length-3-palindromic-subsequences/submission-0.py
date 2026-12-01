class Solution:
    def countPalindromicSubsequence(self, s: str) -> int:
        # EXPLANATION:
        # Record for each character the index it was first and last seen at
        # For each character, count the number of characters that fall
        # between where it was first and last seen
        # Example: For "abca", a was seen first on index 0 and last on index
        # 3, and there are 2 distinct characters ('b', 'c') between 0 and 3
        # so the answer here is 2 (and correctly so, "aba" and "aca" are
        # the correct palindromic subsequences of length 3 in "abca".
        first, last = {}, {}
        for idx, ch in enumerate(s):
            if ch not in first:
                first[ch] = idx
            last[ch] = idx
        
        total = 0
        for ch in first:
            left = first[ch]
            right = last[ch]
            
            in_mid = set()
            for i in range(left + 1, right):
                in_mid.add(s[i])
            
            total += len(in_mid)
        
        return total