class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        min_sub = max_sub = best = nums[0]

        for num in nums[1:]:
            candidates = (num, num * min_sub, num * max_sub)
            min_sub = min(candidates)
            max_sub = max(candidates)
            best = max(best, max_sub)

        return best