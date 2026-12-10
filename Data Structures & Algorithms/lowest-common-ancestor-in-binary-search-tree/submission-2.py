# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        nums = [p.val, q.val]
        nums.sort()
        small, big = nums

        def dfs(node):
            print(node.val)
            if node.val > small and node.val < big:
                return node

            if node.val == p.val or node.val == q.val:
                return node
            
            if node.val < small:
                return dfs(node.right)
            
            else:
                return dfs(node.left)

        return dfs(root)