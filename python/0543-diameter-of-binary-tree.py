"""
543. Diameter Of Binary Tree · https://leetcode.com/problems/diameter-of-binary-tree/
2026-11-20 · 30m · skeleton: tree-dfs
O(n) time / O(h) space — Call stack of the recursive function worst case is path to deepest node in the tree
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:


        def dfs(node):

            if not node:
                return (-1, -1)

            leftDepth, leftDiameter = dfs(node.left)
            rightDepth, rightDiameter = dfs(node.right)

            leftDepth += 1
            rightDepth += 1

            maxDepth = max(leftDepth, rightDepth)
            diameter = max(leftDepth + rightDepth, leftDiameter, rightDiameter)

            return (maxDepth, diameter)


        return dfs(root)[1]
