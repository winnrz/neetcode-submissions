class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        global_max, curr_max = nums[0], 0
        left = 0

        for right in range(len(nums)):
            curr_max += nums[right]
            global_max = max(curr_max, global_max)

            if curr_max < 0:
                left = right + 1
                curr_max = 0
        
        return global_max









    