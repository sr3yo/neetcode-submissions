class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        for index, word in enumerate(strs):
            s += str(len(word))
            s += " "
            s += word
        return s


    "5 23 123 a$b5 9q2434 bruh"

    def decode(self, s: str) -> List[str]:
        i = 0
        words = []     
        while i < len(s):
            j = i

            while s[j] != " ":
                j += 1

            length = int(s[i:j])
            start = j + 1
            words.append(s[start: start + length])
            i = start + length
        
        return words





            









