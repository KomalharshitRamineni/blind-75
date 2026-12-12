"""
1343. Number of Sub-arrays of size k and average greater than or equal to threshold · https://leetcode.com/problems/number-of-sub-arrays-of-size-k-and-average-greater-than-or-equal-to-threshold/
2026-12-11 · 7m · skeleton: sliding-window
O(n) time / O(1) space - Scanning through input and maintaining constant extra memory
"""

class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:

        left = 0
        total = 0
        res = 0

        for i in range(k):
            total += arr[i]

        if total/k >= threshold:
            res += 1

        for right in range(k, len(arr)):

            total += arr[right]
            total -= arr[left]
            left += 1

            if total/k >= threshold:
                res += 1


        return res
        