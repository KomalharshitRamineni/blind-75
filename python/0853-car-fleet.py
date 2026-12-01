"""
853. Car Fleet · https://leetcode.com/problems/car-fleet/
2026-12-01 · 25m · skeleton: stack
O(nlogn) time / O(n) space - identifying coord space and combining and sorting
"""

class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        
        positions = [[p,s] for p, s in zip(position, speed)]
        stack = []
        for p, s in reversed(sorted(positions)):
            #We compute the x where it will get to target
            #dis/speed
            stack.append((target - p) / s)
            if len(stack) >=2 and stack[-1] <= stack[-2]:
                stack.pop()

        return len(stack)