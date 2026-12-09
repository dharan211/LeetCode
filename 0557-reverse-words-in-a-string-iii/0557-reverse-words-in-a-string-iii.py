class Solution:
    def reverseWords(self, s: str) -> str:
        s = s[::-1]
        s = list(map(str,s.split()))
        x = s[::-1]

        return " ".join(x)