class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        a = ""
        for i in digits:
            a = a+str(i)
        
        b = int(a)+1
        c = str(b)
        d = []

        for i in range(len(c)):
            d.append(int(c[i]))
        
        return d