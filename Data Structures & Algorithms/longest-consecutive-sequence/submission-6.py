class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        global_max = 0

        for num in nums_set:
            if num - 1 not in nums_set:
                local_max = 0

                while num + local_max in nums_set:
                    local_max += 1
                
                global_max = max(global_max, local_max)
            
        return global_max

                
            



        





    
            


        



        