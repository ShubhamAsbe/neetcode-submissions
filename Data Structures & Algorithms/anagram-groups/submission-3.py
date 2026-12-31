from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d=defaultdict(list)
        for word in strs:
            count=[0]*26
            for w in word:
                count[ord(w) - ord('a')]+=1
            d[tuple(count)].append(word)
        output=[]
        for value in d.values():
            output.append(value)
        return output

        