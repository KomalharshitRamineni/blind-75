"""
377. Combination Sum IV · https://leetcode.com/problems/combination-sum-iv/
2026-12-15 · 30m · skeleton: dp-1d-bottomup
O(n * m) time / O(n) space — Understanding exactly what the recursive function is mmakes it easier to do bottom up.
"""

class Solution:
    def combinationSum4(self, nums: list[int], target: int) -> int:
        
        def dp(value, cache):
            if value in cache:
                return cache[value]

            if value < 0:
                return 0
            if value == 0:
                return 1

            res = 0
            for num in nums:
                res += dp(value - num, cache)

            cache[value] = res
            return cache[value]

        return dp(target, {})

        # dp = [0] * (target + 1)
        # dp[0] = 1

        # for i in range(len(dp)):
        #     for num in nums:
        #         if num + i <= target:
        #             dp[num + i] += dp[i]

        # return dp[-1]
