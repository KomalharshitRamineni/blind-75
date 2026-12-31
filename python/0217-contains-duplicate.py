"""
217. Contains Duplicate · https://leetcode.com/problems/contains-duplicate/
2026-12-15 · 2m · skeleton: none
O(n) / O(n) - going through input maintaining set of size input
"""


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        setA = set()
        for num in nums:
            if num in setA:
                return True
            else:
                setA.add(num)

        return False