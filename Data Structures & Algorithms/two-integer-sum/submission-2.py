class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapp = {} 

        for i, num in enumerate(nums):
            y = target - num
            if y in mapp:
                return [mapp[y], i]
            else:
                mapp[num] = i
        return [0, 1]
       

      
        
        

        
        