class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        rankings = [[] for _ in range(len(nums) + 1)]

        counter = {}

        for num in nums:
            if num in counter:
                counter[num] += 1
            else:
                counter[num] = 1
        
        for keys in counter.keys():
            rankings[counter[keys]].append(keys)

        for i in range(len(rankings) - 1, 0, -1):
            for num in rankings[i]:
                res.append(num)
                k -= 1

            if k == 0:
                return res





        