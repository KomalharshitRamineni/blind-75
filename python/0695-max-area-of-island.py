"""
695. Max Area of Island · https://leetcode.com/problems/max-area-of-island/
2026-12-13 · 20m · skeleton: graph-bfs-grid
O(m*n) time / O(m*n) space — Go through grid and perform bfs, without recomputing previous calls
"""


from collections import deque

class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]


        def bfs(row, col):

            queue = deque()
            visited = set()
            queue.append((row, col))
            visited.add((row, col))

            while queue:
                
                curR, curC = queue.popleft()
                for r, c in directions:

                    newR, newC = curR + r, curC + c

                    if ((not ((newR < 0 or newR >= ROWS) or 
                        (newC < 0 or newC >= COLS) or
                        (grid[newR][newC] == 0)) and
                        ((newR, newC) not in visited))):

                        queue.append((curR + r, curC + c))
                        visited.add((curR + r, curC + c))


            return visited

        max_area = 0
        islands = set()

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 1 and (row, col) not in islands:
                        newIsland = bfs(row, col)
                        islands.update(newIsland)
                        max_area = max(max_area, len(newIsland)) 

        return max_area