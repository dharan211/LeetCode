# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        res = []
        def _traverse(node: Node | None):
            res = []
        def dfs(node: TreeNode | None) -> None:
            if not node:
                return
            dfs(node.left)          # Explore left subtree
            res.append(node.val)    # Process current node (Inorder)
            dfs(node.right)         # Explore right subtree
        dfs(root)
        return res