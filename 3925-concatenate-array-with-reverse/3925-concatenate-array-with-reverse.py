class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        rnums=[]
        rnums = nums[::-1]
        nums.extend(rnums)
        
        return nums