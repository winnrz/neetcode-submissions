class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        word_dict = defaultdict(list)
        res = []

        for word in strs:
            sorted_word = "".join(sorted(word))

            word_dict[sorted_word].append(word)
        
        for keys in word_dict:
            res.append((word_dict[keys]))
        
        return res
            



            
            
        