class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        rnums=[]
        rnums = nums[::-1]
        for i in rnums:
            nums.append(i)
        
        return nums