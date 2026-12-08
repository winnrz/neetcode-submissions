class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}

        def backtrack(target):
            if target == 0:
                return 0
            if target in memo:
                return memo[target]

            best = float('inf')
            for num in coins:
                if target - num >= 0:
                    best = min(best, backtrack(target - num) + 1)

            memo[target] = best
            return best

        result = backtrack(amount)
        return result if result != float('inf') else -1