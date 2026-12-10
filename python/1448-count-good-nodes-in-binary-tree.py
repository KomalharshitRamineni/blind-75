"""
1448. Count Good Nodes In Binary Tree · https://leetcode.com/problems/count-good-nodes-in-binary-tree/
2026-12-10 · 8m · skeleton: tree-dfs
O(n) time / O(h) space - Travesring whole tree, worst case dfs stores height of the tree
"""


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        

        stack = [(root, root.val)]
        res = 0

        while stack:

            cur, greatest = stack.pop()

            if cur.val >= greatest:
                res+=1

            if cur.right:
                stack.append((cur.right, max(greatest, cur.right.val)))
            if cur.left:
                stack.append((cur.left, max(greatest, cur.left.val)))


        return res
