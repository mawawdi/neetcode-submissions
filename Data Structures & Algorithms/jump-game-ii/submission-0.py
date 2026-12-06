class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        left, right = 0, 0
        count = -1
        while left < n and right < n:
            best = min(left + nums[left], n - 1)
            for i in range(left + 1, right + 1):
                best = max(best, min(i + nums[i], n - 1))
            left = right + 1
            right = best
            count += 1
        
        return count
        