from collections import defaultdict
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapp = defaultdict(int)

        for index, num in enumerate(nums):
            difference = target - num
            if difference in mapp:
                return [mapp[difference], index]
            else:
                mapp[num] = index
        return [0,0]
        