class Solution:
    def isPalindrome(self, s: str) -> bool:
        a = []
        for i in s:
            if i.isalpha():
                a.append(i.lower())
            elif i.isnumeric():
                a.append(i)
        
        
        return a == a[::-1]
                
                