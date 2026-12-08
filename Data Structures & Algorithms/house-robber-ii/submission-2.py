class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        if n <= 2:
            return max(nums)
        
        def rob_line(houses):
            prev_1, prev_2 = 0, 0

            for house in houses:
                tmp = max(prev_1, house + prev_2)
                prev_2 = prev_1
                prev_1 = tmp
            
            return prev_1
        
        return max(rob_line(nums[1:]), rob_line(nums[:n - 1]))
        
        

        


            



        