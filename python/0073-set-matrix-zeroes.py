"""
73. Set Matrix Zeroes · https://leetcode.com/problems/set-matrix-zeroes/
2026-12-16 · 30m · skeleton: none
O(n * m) time / O(1) space — Store what changes need to be made to values as we traverse them instead of maintaining a separate array
"""

class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """

        m, n = len(matrix), len(matrix[0])
        rowZero = False

        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    matrix[0][j] = 0
                    if i > 0:
                        matrix[i][0] = 0
                    else:
                        rowZero = True

        for i in range(1, m):
            for j in range(1, n):
                if matrix[0][j] == 0 or matrix[i][0] == 0:
                    matrix[i][j] = 0
                

        if matrix[0][0] == 0:
            for row in range(m):
                matrix[row][0] = 0

        if rowZero:
            for col in range(n):
                matrix[0][col] = 0



        # m, n = len(matrix), len(matrix[0])

        # for i in range(m):
        #     for j in range(n):
        #         matrix[i][j] = (matrix[i][j], matrix[i][j])

        # for i in range(m):
        #     for j in range(n):
        #         old, new = matrix[i][j]
        #         if old == 0:

        #             for col in range(n):
        #                 old, new = matrix[i][col]
        #                 matrix[i][col] = (old, 0)

        #             for row in range(m):
        #                 old, new = matrix[row][j]
        #                 matrix[row][j] = (old, 0)

        # for i in range(m):
        #     for j in range(n):
        #         old, new = matrix[i][j]
        #         matrix[i][j] = new
