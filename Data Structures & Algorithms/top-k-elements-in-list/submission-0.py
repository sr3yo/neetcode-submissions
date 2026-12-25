class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        checker = {}
        buckets = [[] for _ in range (len(nums) + 1)]
        mostFreq = []
        for num in nums:
            if num in checker:
                checker[num] += 1
            else:
                checker[num] = 1
        
        for keys in checker:
            buckets[checker[keys]].append(keys)
        
        for i in range(len(buckets)-1 , -1, -1):
            for num in buckets[i]:
                if k > 0:
                    mostFreq.append(num)
                    k-=1
                else:
                    break
        return mostFreq


            



#{3 : 2, 1 : 4, 5 : 6, 7 : 1, 2 : 4}
#[[2], [3], [4], [5]]
                
                







        
