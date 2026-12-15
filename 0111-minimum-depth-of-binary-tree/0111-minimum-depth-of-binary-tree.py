# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        
        left = self.minDepth(root.left)
        right  = self.minDepth(root.right)
        
        if not right or not left:
            return 1+max(left, right)

        return 1 + min(left,right)
       


    """
        res = []

        q = collections.deque()
        q.append(root)

        while q:
            n = len(q)
            level = []
            for i in range(n):
                node = q.popleft()
                if node:
                    level.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            if level:
                res.append(level)
        return res
    """