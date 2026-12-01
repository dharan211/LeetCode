class Solution:
    def firstPalindrome(self, words: list[str]) -> str:
        x = []
        for i in words:
            if i == i[::-1]:
                x.append(i)
        
        while x:
            return x[0]
        else:
            return ""
        