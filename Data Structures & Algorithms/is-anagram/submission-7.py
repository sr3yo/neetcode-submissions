class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        mapp1 = {}
        mapp2 = {}

        for char in s:
            if char in mapp1:
                mapp1[char] += 1
            else:
                mapp1[char] = 1
                
        for char2 in t:
            if char2 in mapp2:
                mapp2[char2] +=1
            else:
                mapp2[char2] = 1
       
        return mapp1 == mapp2
      
        

        