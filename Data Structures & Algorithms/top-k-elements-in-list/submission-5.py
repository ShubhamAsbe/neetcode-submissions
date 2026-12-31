from collections import Counter,defaultdict
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # count=Counter(nums)
        # max_heap=[(-value,key) for key,value in count.items()]
        # heapq.heapify(max_heap)
        # ans=[]
        # while k:
        #     ans.append(heapq.heappop(max_heap)[1])
        #     k-=1
        # return ans
        
        count=defaultdict(int)
        m=0
        for num in nums:
            count[num]+=1
            m=max(m,count[num])
        
        buckets=[[] for _ in range(m+1)]

        for key,value in count.items():
            buckets[value].append(key)

        ans=[]
        for i in range(m,0,-1):
            ans.extend(buckets[i])
            if len(ans)==k:
                return ans
            