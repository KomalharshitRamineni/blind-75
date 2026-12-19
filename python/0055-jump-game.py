"""
55. Jump Game · https://leetcode.com/problems/jump-game/
2026-12-19 · 12m · skeleton: dp-1d-bottomup (commented out); the greedy version has no template
O(n) time / O(1) space — One number, the furthest index reachable so far, replaces the whole dp table
"""


class Solution:
    def canJump(self, nums: list[int]) -> bool:

        furthest = 0

        for i in range(len(nums)):

            if i > furthest:
                break

            furthest = max(furthest, i + nums[i])

        return True if furthest >= len(nums)-1 else False


        # First version, bottom-up DP: O(n^2) time / O(n) space
        # dp = [False] * len(nums)
        # dp[-1] = True

        # for i in range(len(nums)-2, -1, -1):
        #     for j in range(i, min(len(nums), i + 1 + nums[i])):
        #         if dp[j]:
        #             dp[i] = True
        #             break

        # return dp[0]
