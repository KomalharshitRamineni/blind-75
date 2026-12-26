"""
238. Product of Array Except Self · https://leetcode.com/problems/product-of-array-except-self/
2026-12-21 · 30m · skeleton: none
O(n) time / O(1) space, one pass from each side; the output array isn't counted
"""


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        

        n = len(nums)

        res = [0] * n
        prefix = 1

        for i in range(n):
            res[i] = prefix
            prefix *= nums[i]
        
        postfix = 1

        for i in range(n -1 , -1, -1):
            res[i] *= postfix
            postfix *= nums[i]

        return res
