"""
399. Evaluate Division · https://leetcode.com/problems/evaluate-division/
2026-12-09 · 40m · skeleton: graph-dfs (Weighted)
O(V + E + Q(V + E)) time / O(V + E + Q) space — We create a weighted graph and traverse that graph per query
"""


class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        
        graph = {}

        for i in range(len(equations)):

            a, b = equations[i]

            if not graph.get(a):
                graph[a] = []
            if not graph.get(b):
                graph[b] = []

            graph[a].append((b, values[i]))
            graph[b].append((a, 1/values[i]))
            

        def dfs(start, target):
            
            visited = set()

            stack = [(start, 1)]

            while stack:

                cur, weight = stack.pop()
                if cur in visited:
                    continue
                else:

                    visited.add(cur)

                    if cur == target:
                        return weight

                    for nei in graph[cur]:
                        node, val = nei
                        stack.append((node, weight * val))

            return -1

        res = []

        for a, b in queries:

            if (a not in graph) or (b not in graph):
                res.append(float(-1))
            else:
                res.append(dfs(a,b))
            
        return res

