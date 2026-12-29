import heapq
from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        heap = []
        freq = defaultdict(int)
        top_k = []

        for num in nums:
            freq[num] += 1
        
        for num, count in freq.items():
            heapq.heappush(heap, (-count, num))
        
        for _ in range(k):
            count, num = heapq.heappop(heap)
            top_k.append(num)
        
        return top_k




        
        

        



        