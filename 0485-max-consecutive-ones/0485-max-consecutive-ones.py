class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count = 0
        tempMax = 0
        for i in range(len(nums)):
            if nums[i]==1:
                count = count + 1
                tempMax = max(tempMax,count)
            if nums[i] == 0:
                count = 0        
        
        return tempMax 
                

        