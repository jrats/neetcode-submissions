class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n==1:
            return nums[0]
        def dp(nums):
            prev1 = 0
            prev2 = 0
            for money in nums:
                current = max(prev1, prev2+money)
                prev2 = prev1
                prev1 = current
            return prev1
        return max(dp(nums[:n-1]), dp(nums[1:n]))
        