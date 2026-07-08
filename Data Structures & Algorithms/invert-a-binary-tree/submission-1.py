# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root:
            if root.left:
                root.left = self.invertTree(root.left)
            if root.right:
                root.right = self.invertTree(root.right)
            return TreeNode(val=root.val, left=root.right, right=root.left)
        else:
            return None
        