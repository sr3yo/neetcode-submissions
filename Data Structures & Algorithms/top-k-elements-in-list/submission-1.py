from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mapp = defaultdict(int)
        buckets = [[] for _ in range (len(nums) + 1)]
        for num in nums:
            mapp[num] +=1
            
        
        for num in mapp:
            buckets[mapp[num]].append(num)

        result = []

        for freq in range(len(nums), 0, -1):
            for num in buckets[freq]:
                result.append(num)
                k-=1
                if k == 0:
                    break
            if k == 0:
                break
        return result
                    



        