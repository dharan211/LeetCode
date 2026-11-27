class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        if target not in nums:
            nums.append(target)
            nums.sort()
        for i in nums:
            if i == target:
                return nums.index(i)
            
    

                
        