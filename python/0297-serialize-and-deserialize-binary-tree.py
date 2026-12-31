"""
297. Serialize and Deserialize binary tree · https://leetcode.com/problems/serialize-and-deserialize-binary-tree/
2026-12-31 · 30m · skeleton: tree-dfs
O(n) time / O(n) space — traversing through all of input tree
"""


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Codec:

    def serialize(self, root: Optional[TreeNode]) -> str:
        res = []
        def dfs(node):
            
            if not node:
                res.append('N')
                return

            res.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)

        out = ""
        for x in res:
            out += x + ','

        return out[:-1]
        """Encodes a tree to a single string.
        """
        

    def deserialize(self, data: str) -> Optional[TreeNode]:
        """Decodes your encoded data to tree.
        """

        obj = data.split(',')
        index = -1

        def dfs():
            nonlocal index
            index += 1

            if obj[index] == 'N':
                return None

            node = TreeNode(int(obj[index]))
            node.left = dfs()
            node.right = dfs()
            
            return node

        return dfs()

        

# Your Codec object will be instantiated and called as such:
# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# tree = ser.serialize(root)
# ans = deser.deserialize(tree)
# return ans