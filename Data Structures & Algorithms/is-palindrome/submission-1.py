class Solution:
    def isPalindrome(self, s: str) -> bool:
        formatted_s = ""

        for string in s:
            if string.isalnum():
                formatted_s += string.lower()
        
        return formatted_s == formatted_s[::-1]
        