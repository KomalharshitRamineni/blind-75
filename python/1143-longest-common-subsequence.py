"""
1143. Longest Common Subsequence · https://leetcode.com/problems/longest-common-subsequence/
2026-12-26 · 30m · skeleton: dp-2d-grid
O(n x m) time / O(n x m) space - looping through all states storing max for each position
"""



class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        

        m, n = len(text1)+1, len(text2)+1
        dp = [[0] * m for _ in range(n)]

        for j in range(n - 2, -1, -1):
            for i in range(m - 2 , -1, -1):
                
                if text1[i] == text2[j]:
                    dp[j][i] = max(dp[j+1][i], dp[j][i+1], 1 + dp[j+1][i+1])
                else:
                    dp[j][i] = max(dp[j+1][i], dp[j][i+1])

        return dp[0][0]


        # cache = {}
        # def dp(i, j):

        #     if (i, j) in cache:
        #         return cache[(i, j)]

        #     if i == len(text1) or j == len(text2):
        #         return 0


        #     if text1[i] == text2[j]:
        #         cache[(i, j)] = 1 + dp(i + 1, j + 1)
        #     else:
        #         cache[(i, j)] = max(dp(i, j + 1), dp(i + 1, j))

        #     return cache[(i, j)]

        # return dp(0, 0)