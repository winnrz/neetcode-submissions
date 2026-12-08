class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        output = []
        prefix = 1
        suffix = 1

        output.append(prefix)

        for i in range(1, n):
            prefix *= nums[i - 1]
            output.append(prefix)

        for i in range(n - 2, -1, -1):
            suffix *= nums[i + 1] 
            output[i] = suffix * output[i]
        
        return output
        
        



        

        
        