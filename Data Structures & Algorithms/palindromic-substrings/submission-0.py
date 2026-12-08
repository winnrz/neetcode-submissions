class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        count = 0

        def expand_around_center(i, j):
            nonlocal count

            while i >= 0 and j < n and s[i] == s[j]:
                count += 1
                i -= 1
                j += 1
        
        for c in range(n):
            expand_around_center(c, c)
            expand_around_center(c, c + 1)
        
        return count
    

            




            


        