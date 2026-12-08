class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_dict = defaultdict(list)
        res = []

        for s in strs:
            s_sorted = sorted(s)
            key = "".join(s_sorted)

            anagram_dict[key].append(s)
        
        for values in anagram_dict.values():
            res.append(values)
        
        return res

        