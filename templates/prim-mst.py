"""
prim-mst 

Trigger: undirected, weighted graphs: connect every node for the lowest total cost (a minimum spanning tree), above all when every pair can connect, so there are about V² edges. Grows one tree from any start node, always by its cheapest edge out. `union-find` builds the same tree edge by edge (Kruskal's). Complexity: O(E log E) with a heap, which is O(V² log V) when every pair connects
"""

import heapq

def prim_mst(V, E):

    # undirected, weighted: store each edge both ways
    graph = {v: [] for v in V}
    for a, b, weight in E:
        graph[a].append((weight, b))
        graph[b].append((weight, a))

    visited = set()
    min_heap = [(0, V[0])]          # (edge weight, node), any start node
    total_cost = 0

    while min_heap and len(visited) < len(V):
        cost, node = heapq.heappop(min_heap)

        if node in visited:         # stale copy, or an edge that closes a cycle
            continue

        visited.add(node)           # cheapest edge out of the tree: safe to take
        total_cost += cost

        for weight, nei in graph[node]:
            if nei not in visited:
                heapq.heappush(min_heap, (weight, nei))

    if len(visited) < len(V):       # not connected: no spanning tree
        return None

    return total_cost
