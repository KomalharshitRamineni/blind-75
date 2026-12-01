"""
94. Binary Tree Inorder Traversal · https://leetcode.com/problems/binary-tree-inorder-traversal/
2026-11-21 · 5m · skeleton: tree-dfs
O(n) time / O(n) space — Traversing whole tree and storing val for every node
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        
        stack = []
        cur = root
        res = []

        while stack or cur:

            while cur:
                stack.append(cur)
                cur = cur.left

            cur = stack.pop()
            res.append(cur.val)

            cur = cur.right

        return res
