from collections import Counter
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count=Counter(nums)
        max_heap=[(-value,key) for key,value in count.items()]
        heapq.heapify(max_heap)
        ans=[]
        while k:
            ans.append(heapq.heappop(max_heap)[1])
            k-=1
        return ans
        