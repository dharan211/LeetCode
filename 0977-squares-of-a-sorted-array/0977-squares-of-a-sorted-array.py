class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        emp = []
        for i in nums:
            emp.append(i**2)
        
        return sorted(emp)
        