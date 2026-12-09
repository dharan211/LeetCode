class Solution:
    def reverseWords(self, s: str) -> str:
        x = list(map(str,s.split()))
        b = x[::-1]
        
        return " ".join(b)
        