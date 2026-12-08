class Solution:
    def rob(self, nums: List[int]) -> int:
        prev_1, prev_2 = 0, 0
        
        for x in nums:
            tmp = max(x + prev_2, prev_1)
            prev_2, prev_1 = prev_1, tmp
        return prev_1