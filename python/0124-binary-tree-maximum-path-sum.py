"""
124. Binary Tree Maximum Path Sum · https://leetcode.com/problems/binary-tree-maximum-path-sum/
2026-12-29 · 30m · skeleton: tree-dfs
O(n) time / O(n) space — Visiting each node once and computing comparisons
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        


        def dfs(node):

            if not node:
                return 0, float("-inf")

            left, prev_max_left = dfs(node.left)
            right, prev_max_right = dfs(node.right)

            prev_max = max(prev_max_left, prev_max_right)

            max_path = max(node.val, node.val + left, node.val + right)
            subtree_path = max(max_path, left + right + node.val)


            max_sum = max(max_path, subtree_path, prev_max)

            return max_path, max_sum

            
        return dfs(root)[1]