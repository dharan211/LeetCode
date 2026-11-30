class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        cnum = []
        
        for i in range(len(nums1)):
                if nums1[i] in (nums2):
                    cnum.append(nums1[i])
        
        

        return sorted(set(cnum))