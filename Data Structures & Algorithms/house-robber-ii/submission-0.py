class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        if n <= 2:
            return max(nums)
        
        prev_1, prev_2 = 0, 0

        for i in range(0, n - 1):
            tmp = max(prev_1, nums[i] + prev_2)
            prev_2 = prev_1
            prev_1 = tmp
        
        prev_one, prev_two = 0, 0

        for i in range(1, n):
            tmp = max(prev_one, nums[i] + prev_two)
            prev_two = prev_one
            prev_one = tmp
        
        return max(prev_1, prev_one)
        


            



        