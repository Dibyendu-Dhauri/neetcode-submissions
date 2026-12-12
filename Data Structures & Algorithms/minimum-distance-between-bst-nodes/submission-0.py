# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def minDiffInBST(self, root: Optional[TreeNode]) -> int:
        inorder = []
        def dfs(root):
            if not root:
                return 
            dfs(root.left)
            inorder.append(root.val)
            dfs(root.right)
        dfs(root)
        ans = float('inf')
        for i in range(1,len(inorder)):
            ans = min(ans,abs(inorder[i-1] - inorder[i]))
        return ans