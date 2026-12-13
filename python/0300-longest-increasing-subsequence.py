"""
300. Longest Increasing Subsequence · https://leetcode.com/problems/longest-increasing-subsequence/
2026-12-13 · 20m · skeleton: dp-1d-bottomup
O(n^2) time / O(n) space — the scan over every later j; the O(n log n) follow-up keeps the smallest end for each length
"""

class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:

        dp = [1] * len(nums)
        for i in range(len(nums)-2, -1, -1):
            longest = 0
            for j in range(i+1, len(nums)):
                if nums[i] < nums[j]:
                    longest = max(dp[j], longest)

            dp[i] = longest + 1

        return max(dp)


    # Follow-up, O(n log n) time / O(n) space.
    # tails[k] is the smallest number that can end an increasing run of length k + 1.
    # A smaller end is never worse (greedy), and tails stays sorted, so binary search
    # for the first entry >= x: replace it, or append x if there is none.
    # tails is not itself a subsequence; only its length is the answer.
    # e.g. [2, 5, 3, 7, 1] ends as [1, 3, 7], but 1 comes after 7 in nums.
    #
    # def lengthOfLIS(self, nums: list[int]) -> int:
    #     tails = []
    #     for x in nums:
    #         if not tails or x > tails[-1]:
    #             tails.append(x)
    #             continue
    #         lo, hi = 0, len(tails) - 1
    #         while lo < hi:
    #             mid = (lo + hi) // 2
    #             if tails[mid] >= x:
    #                 hi = mid
    #             else:
    #                 lo = mid + 1
    #         tails[lo] = x
    #     return len(tails)
