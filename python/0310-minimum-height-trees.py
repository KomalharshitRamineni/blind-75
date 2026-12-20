"""
310. Minimum Height Trees · https://leetcode.com/problems/minimum-height-trees/
2026-12-20 · 30m · skeleton: graph-dfs-visited
O(n) time / O(n) space; bottleneck is the two BFS passes. The longest path's middle is the answer; a BFS from every node would be O(n^2)
"""

from collections import deque


class Solution:
    def findMinHeightTrees(self, n: int, edges: list[list[int]]) -> list[int]:
        adj = {v: [] for v in range(n)}
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        def bfs(start):
            came_from = {start: None}
            queue = deque([start])
            last = start
            while queue:
                cur = queue.popleft()
                last = cur
                for nei in adj[cur]:
                    if nei not in came_from:
                        came_from[nei] = cur
                        queue.append(nei)
            return last, came_from

        u, _ = bfs(0)
        v, came_from = bfs(u)

        path = []
        while v is not None:
            path.append(v)
            v = came_from[v]

        mid = len(path) // 2
        if len(path) % 2 == 1:
            return [path[mid]]
        return [path[mid - 1], path[mid]]
