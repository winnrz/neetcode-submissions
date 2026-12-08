class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        output = []

        prefix = 1

        output.append(1)

        # [1, 1, 2, 8]

        for i in range(1, n):
            prefix *= nums[i - 1]
            output.append(prefix)
        
        suffix = 1

        for i in range(n - 2, -1, -1):
            suffix *= nums[i + 1]
            output[i] *= suffix
        
        return output


        
        
        
        



        

        
        