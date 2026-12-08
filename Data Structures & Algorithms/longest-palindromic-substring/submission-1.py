class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        start, max_len = 0, 0

        def expand(i: int, j: int) -> None:
            nonlocal start, max_len
            while i >= 0 and j < n and s[i] == s[j]:
                i -= 1
                j += 1
            # After the loop, the palindrome is s[i+1 : j]
            if j - i - 1 > max_len:
                start, max_len = i + 1, j - i - 1

        for c in range(n):
            expand(c, c)      # odd-length palindromes
            expand(c, c + 1)  # even-length palindromes

        return s[start:start + max_len]