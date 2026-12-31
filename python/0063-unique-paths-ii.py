"""
63. Unique Paths II · https://leetcode.com/problems/unique-paths-ii/
2026-12-12 · 18m · skeleton: dp-2d-grid
O(n*m) time / O(n*m) space — solving all subproblems to get to the answer
"""


class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        
        m, n = len(obstacleGrid), len(obstacleGrid[0])


        if obstacleGrid[-1][-1] == 1:
            return 0


        state = [[0] * n for _ in range(m)]

        state[-1][-1] = 1

        for i in range(n-2, -1, -1):
            if obstacleGrid[-1][i] == 1:
                state[-1][i] = 0
            elif state[-1][i+1] == 0:
                state[-1][i] = 0
            else:
                state[-1][i] = 1

        for i in range(m-2, -1, -1):
            if obstacleGrid[i][-1] == 1:
                state[i][-1] = 0
            elif state[i+1][-1] == 0:
                state[i][-1] = 0
            else:
                state[i][-1] = 1


        for i in range(m-2, -1, -1):
            for j in range(n-2, -1, -1):
                if obstacleGrid[i][j] == 1:
                    state[i][j] = 0
                else:
                    state[i][j] = state[i+1][j] + state[i][j+1]

        return state[0][0]