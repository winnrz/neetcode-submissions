class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        counter = {}
        res = []

        for num in nums:
            counter[num] = counter.get(num, 0) + 1
        
        rank = [[] for _ in range(n + 1)]

        for key, value in counter.items():
            rank[value].append(key)
        
        for i in range(n, 0, -1):
            for n in rank[i]:
                res.append(n)
            
            if len(res) == k:
                return res

        



        