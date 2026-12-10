# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        ans = float("-inf")

        def dfs(root):
            nonlocal ans

            if not root:
                return 0

            left = dfs(root.left)
            right = dfs(root.right)

            useable = max(root.val, root.val + left, root.val + right)

            ans = max(ans, useable, root.val + left + right)

            return useable

        dfs(root)
        return ans
            
            
