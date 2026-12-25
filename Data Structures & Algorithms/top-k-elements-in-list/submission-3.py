from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashh = defaultdict(int)
        buckets = [[] for _ in range(len(nums) + 1)]

        for num in nums:
            hashh[num] += 1
        
        for num in hashh:
            buckets[hashh[num]].append(num)

        result = []
        
        for bucket in reversed(buckets):
            for num in bucket:
                result.append(num)
                k -= 1
                if k == 0:
                    break
            if k == 0:
                break
        return result
                

        

        