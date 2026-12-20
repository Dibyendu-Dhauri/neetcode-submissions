# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        inorder = []
        ans = float('inf')
        def dfs(root):
            if not root:
                return
            nonlocal ans
            left = dfs(root.left)
            inorder.append(root.val)
            right = dfs(root.right)
            return
            
        dfs(root)
        for i in range(1,len(inorder)):
            ans = min(ans, abs(inorder[i] - inorder[i-1]))
        return ans
