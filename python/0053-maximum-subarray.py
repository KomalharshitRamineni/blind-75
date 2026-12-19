"""
53. Maximum Subarray · https://leetcode.com/problems/maximum-subarray/
2026-12-18 · 12m · skeleton: dp-1d-bottomup
O(n) time / O(1) space — Working through input only holding 2 extra variables in memory
"""


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:


        fx1 = nums[-1]
        max_seen = nums[-1]

        for i in range(len(nums)-2, -1, -1):

            fx0 = max(nums[i], nums[i] + fx1)
            max_seen = max(max_seen, fx0)
            fx1 = fx0

        return max_seen