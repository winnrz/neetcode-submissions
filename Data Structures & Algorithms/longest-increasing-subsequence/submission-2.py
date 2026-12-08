class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [1] * n

        for j in range(n - 1, -1, -1):
            for i in range(j + 1, n):
                if nums[j] < nums[i]:
                    dp[j] = max(dp[j], 1 + dp[i])
        
        return max(dp)

        