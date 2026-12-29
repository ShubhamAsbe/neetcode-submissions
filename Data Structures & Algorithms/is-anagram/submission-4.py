from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        d=defaultdict(int)

        for i,j in zip(s,t):
            d[i]+=1
            d[j]-=1
        
        for i,j in d.items():
            if j>0:
                return False
        return True  
        