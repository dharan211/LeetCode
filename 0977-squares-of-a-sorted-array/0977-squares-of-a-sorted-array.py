class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        x = []
        for i in nums:
            x.append(i**2)
        
        return sorted(x)
