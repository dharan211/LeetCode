class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        c = None
        count = 0
        
        for i in nums:
            if count==0:
                c = i
            if c == i:
                count+=1
            else:
                count-=1
        return c

        