"""
1425. Constrained Subsequence Sum · https://leetcode.com/problems/constrained-subsequence-sum/
2026-12-05 · 30m · skeleton: dp-1d-bottomup, monotonic-deque
O(n) time / O(n) space - Looping through input, deque pushes and pops elements at most once
"""

from collections import deque

class Solution:
    def constrainedSubsetSum(self, nums: list[int], k: int) -> int:
        
        n = len(nums)
        dp = [0] * n
        max_deque = deque()  # indices whose dp values decrease from front to back

        for i in range(n - 1, -1, -1):

            if max_deque and max_deque[0] > i + k:
                max_deque.popleft()

            dp[i] = nums[i] + max(0, dp[max_deque[0]] if max_deque else 0)

            while max_deque and dp[i] > dp[max_deque[-1]]:
                max_deque.pop()
                
            max_deque.append(i)

        return max(dp)