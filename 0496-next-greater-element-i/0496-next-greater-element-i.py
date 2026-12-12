class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nextgreater = {}
        stack = []

        for num in nums2:
            while stack and num > stack[-1]:
                smaller_num = stack.pop()
                nextgreater[smaller_num] = num
            stack.append(num)
        
        return [nextgreater.get(x,-1) for x in nums1]

        