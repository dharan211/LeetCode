class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        c = []
        i = 0

        while i < len(word1) or i < len(word2):
            if i < len(word1):
                c.append(word1[i])
            if i < len(word2):
                c.append(word2[i])
            
            i +=1

        return ''.join(c)