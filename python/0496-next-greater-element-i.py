"""
496. Next Greater Element I · https://leetcode.com/problems/next-greater-element-i/
2026-12-04 · 12m · skeleton: monotonic-stack
O(n + m) time / O(n + m) space — Monotonic stack, elemnts popped and pushed at most once, therefore linear time compleixty
"""


class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        

        nextGreatest = {num:-1 for num in nums2}

        dec_stack = []

        for i in range(len(nums2)):

            while dec_stack and nums2[dec_stack[-1]] < nums2[i]:
                cur = dec_stack.pop()
                nextGreatest[nums2[cur]] = nums2[i]
            
            dec_stack.append(i)
        
        res = [nextGreatest[num] for num in nums1]

        return res
