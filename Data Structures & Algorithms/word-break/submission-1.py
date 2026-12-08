class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        word_dict = set(wordDict)
        dp = [False] * (n + 1)
        dp[0] = True

        for j in range(1, n + 1):
            for i in range(j):
                if dp[i] and s[i : j] in word_dict:
                    dp[j] = True
                    break
        
        return dp[n]


        

            
        