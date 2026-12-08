class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
            
        sorted_nums = list(sorted((set(nums))))
        local_max = global_max = 1

        print(sorted_nums)

        for i in range(1, len(sorted_nums)):
            if sorted_nums[i] == sorted_nums[i - 1] + 1 or sorted_nums[i] == sorted_nums[i - 1] - 1 :
                local_max += 1
                global_max = max(local_max, global_max)
    
            else:
                local_max = 1
        
        return global_max

            


        



        