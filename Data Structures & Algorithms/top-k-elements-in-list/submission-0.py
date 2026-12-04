from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        counter = Counter(nums)

        result = []
        min_heap = []

        for key,value in counter.items():
            heapq.heappush(min_heap,[-value,key])
        for i in range(k):
           value,key =  heapq.heappop(min_heap)
           result.append(key)
        return result

        


        


        