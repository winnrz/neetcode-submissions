class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        max_profit = 0
        prev = 0
        curr = 1

        while curr < n:
            if prices[curr] < prices[prev]:
                prev = curr
                curr += 1
            else:
                max_profit = max(max_profit, prices[curr] - prices[prev])
                curr += 1
            
        
        return max_profit



        