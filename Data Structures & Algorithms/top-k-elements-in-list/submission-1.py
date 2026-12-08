class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        rank = []
        nums_count = Counter(nums)
        res = []

        for keys in nums_count:
            rank.append(nums_count[keys])
        
        rank.sort(reverse = True)

        rank = rank[:k]

        for num in set(nums):
            if nums_count[num] in rank:
                res.append(num)
        
        return res[:k]

        

        