"""
64. Minimum Path Sum · https://leetcode.com/problems/minimum-path-sum/
2026-11-20 · 30m · skeleton: dp-2d-grid
O(m*n) time / O(n) space — Only a row needed to be held in memory at a time
"""

class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        
        m, n = len(grid), len(grid[0])


        memo = [grid[m-1][n-1]] * n
        #Then we go back wards
        for i in range(n-2,-1,-1):
            memo[i] = memo[i+1] + grid[m-1][i]

        for i in range(m-2,-1,-1):
            newMemo = [grid[i][n-1]] * n
            newMemo[-1] = newMemo[-1] + memo[-1]

            for j in range(n-2, -1, -1):

                right = newMemo[j+1] + grid[i][j] 
                down = memo[j] + grid[i][j] 
                newMemo[j] = min(right, down)

            memo = newMemo

        return memo[0]