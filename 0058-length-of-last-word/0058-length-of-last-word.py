class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        x = s.split()
        l = len(x[-1])
        return l
        