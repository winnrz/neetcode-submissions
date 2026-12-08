class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        bucket = { ''.join(sorted(s)): [] for s in strs  }
        res = []

        for s in strs:
            s_sorted = ''.join(sorted(s))

            if s_sorted in bucket:
                bucket[s_sorted].append(s)

        for value in bucket.values():
            res.append(value)
        
        return res
        
        
           
            

        