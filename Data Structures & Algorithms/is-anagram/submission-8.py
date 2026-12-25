class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        first = {}
        second = {}

        for char in s:
            if char in first:
                first[char] += 1
            else:
                first[char] = 0
        
        for char in t:
            if char in second:
                second[char] +=1
            else:
                second[char] = 0
        
        return first == second
        