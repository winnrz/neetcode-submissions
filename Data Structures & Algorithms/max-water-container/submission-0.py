class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        max_h = 0

        l = 0
        r = n - 1

        while l < r:
            height = (r - l) * min(heights[l], heights[r])
            if heights[l] < heights[r]:
                max_h = max(max_h, height)
                l += 1
            elif heights[r] < heights[l]:
                max_h = max(max_h, height)
                r -= 1
            else:
                max_h = max(max_h, height)
                l += 1
                r -= 1
        
        return max_h



        