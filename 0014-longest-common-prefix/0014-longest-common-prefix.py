class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        strs = sorted(strs)
        first = strs[0]
        last = strs[-1]
        result = ""
        for i in range(0,len(first)):
            if first[i] == last[i]:
                result = result+first[i]
            else:
                break
            
        return result
