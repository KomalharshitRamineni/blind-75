"""
1406. Stone Game III · https://leetcode.com/problems/stone-game-iii/
2026-12-08 · 30m · skeleton: dp
O(n) time / O(n) space - Solving each sub problem once, recursive esentially works post order so bottom up
"""

class Solution:
    def stoneGameIII(self, stoneValue: list[int]) -> str:
        
        # def dfs(i, cache):

        #     if i in cache:
        #         return cache[i]

        #     if i == len(stoneValue):
        #         return 0

        #     res = float("-inf")
        #     for j in range(i, min(i+3,len(stoneValue))):
        #         res = max(res, sum(stoneValue[i: j+1]) - dfs(j + 1, cache))

        #     cache[i] = res

        #     return cache[i]

        # res = dfs(0, {})
        

        dp = [float("-inf")] * (len(stoneValue) + 1)
        dp[-1] = 0

        for i in range(len(stoneValue) - 1, -1, -1):
        
            total = 0
            for j in range(i, min(i + 3, len(stoneValue))):
                total += stoneValue[j]
                dp[i] = max(dp[i], total - dp[j + 1])


        res = dp[0]


        if res > 0:
            return "Alice"
        elif res < 0:
            return "Bob"
        else:
            return "Tie"






