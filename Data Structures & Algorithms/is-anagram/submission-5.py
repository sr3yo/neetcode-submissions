class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        hashMapOne = {}
        hashMapTwo = {}
        for i, char in enumerate(s):
            if char in hashMapOne:
                hashMapOne[char] += 1
            else:
                hashMapOne[char] = 1
        for j, char in enumerate(t):
            if char in hashMapTwo:
                hashMapTwo[char] +=1
            else:
                hashMapTwo[char] = 1
        
        if hashMapOne == hashMapTwo:
            return True
        return False


        
            