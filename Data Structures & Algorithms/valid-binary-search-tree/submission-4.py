# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(left_boundary,root, right_boundary):
            if not root:
                return 0
            
            left = dfs(left_boundary, root.left, root)
            right = dfs(root, root.right, right_boundary)
            if left == -1 or right == -1:
                return -1
            if root.val <= left_boundary.val or root.val >= right_boundary.val:
                return -1
            return root
        
        return dfs(TreeNode(float('-inf')), root, TreeNode(float('inf'))) != -1