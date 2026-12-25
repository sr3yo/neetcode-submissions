from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mapp = defaultdict(int)
        result = []
        buckets = [[] for i in range(len(nums) + 1)]
        for num in nums:
            mapp[num] += 1

        for num2 in mapp:
            buckets[mapp[num2]].append(num2)
        
        for bucket in reversed(buckets):
            for num in bucket:
                result.append(num)
                k-=1

                if k == 0:
                    break
            if k == 0:
                break
        return result