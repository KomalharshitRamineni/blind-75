"""
1584. Min Cost to Connect All Points · https://leetcode.com/problems/min-cost-to-connect-all-points/
2026-12-16 · 30m · skeleton: Prim's MST with a min-heap (no template); Kruskal's (union-find) commented out
O(n^2 log n) time / O(n^2) space, n points: about n^2 edges, each through the heap at most once at O(log n)
"""
import heapq
class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:


        N = len(points)
        graph = {v: [] for v in range(N)}
        for i in range(N):
            x1, y1 = points[i]
            for j in range(i + 1, N):
                x2, y2 = points[j]
                dist = abs(x1 - x2) + abs(y1 - y2)
                graph[i].append([dist, j])
                graph[j].append([dist, i])


        res = 0
        visited = set()
        min_heap = [[0, 0]]

        while len(visited) < N:

            cost, node = heapq.heappop(min_heap)

            if node in visited:
                continue

            res += cost
            visited.add(node)

            for neiCost, nei in graph[node]:
                if nei not in visited:
                    heapq.heappush(min_heap, [neiCost, nei])

        return res




        # parents = [i for i in range(len(points))]
        # rank = [1] * len(points)

        # def find(a):

        #     cur = a
        #     while parents[cur] != cur:
        #         parents[cur] = parents[parents[cur]]
        #         cur = parents[cur]

        #     return cur


        # def union(a, b):
        #     A, B = find(a), find(b)
        #     if A == B:
        #         return False

        #     if rank[A] <= rank[B]:
        #         parents[A] = B
        #         rank[B] += rank[A]
        #     else:
        #         parents[B] = A
        #         rank[A] += rank[B]
        #     return True



        # edges = []

        # for i in range(len(points)):
        #     for j in range(len(points)):
        #         if i != j:

        #             xi, yi = points[i]
        #             xj, yj = points[j]

        #             distance = abs(xi-xj) + abs(yi-yj)
        #             edge = (i, j)
        #             heapq.heappush(edges, (distance, edge))

        # cost = 0
        # while edges:

        #     distance, edge = heapq.heappop(edges)
        #     a, b = edge
        #     if union(a, b):
        #         cost += distance


        # return cost
