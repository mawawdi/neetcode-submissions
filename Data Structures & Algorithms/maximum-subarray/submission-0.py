class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        last = nums[0]
        best = nums[0]
        for i in range(1, len(nums)):
            last = max(last + nums[i], nums[i])
            best = max(best, last)
        
        return best