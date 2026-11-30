class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        l = range(len(nums)+1)
        for i in l:
            if i  not in nums:
                return i
        