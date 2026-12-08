class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        count = {}
        res = []

        freq = [[] for _ in range(n + 1)]

        for num in nums: # Count = Counter(nums)
            count[num] = count.get(num, 0) + 1
        
        for num, c in count.items():
            freq[c].append(num)
        
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)

                if len(res) == k:
                    return res
            


        