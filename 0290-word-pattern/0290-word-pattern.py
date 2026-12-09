class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        mapSt, mapTs = {}, {}
        s = list(map(str,s.split()))

        if len(s) != len(pattern):
            return False

        for c1,c2 in zip(pattern, s):
            if((c1 in mapSt and mapSt[c1] != c2) or (c2 in mapTs and mapTs[c2] != c1)):
                return False
            mapSt[c1] = c2
            mapTs[c2] = c1
        return True
        