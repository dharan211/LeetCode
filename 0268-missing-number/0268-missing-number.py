class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        l = range(len(nums)+1)
        return sum(l) - sum(nums)
        