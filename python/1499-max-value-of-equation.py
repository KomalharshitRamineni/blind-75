"""
1499. Max Value of Equation · https://leetcode.com/problems/max-value-of-equation/
2026-12-06 · 30m · skeleton: monotonic-deque
O(n) time / O(n) space - Going through input and pushing and popping from queue at most once
"""


from collections import deque


class Solution:
    def findMaxValueOfEquation(self, points: list[list[int]], k: int) -> int:
        


        max_queue = deque()
        max_queue.append((points[0][1] - points[0][0], 0))
        res = float("-inf")

        for cur in range(1, len(points)):

            #Here we want to check if last is out of range 
            while max_queue and points[cur][0] - points[max_queue[0][1]][0] > k:
                max_queue.popleft()


            #So then at this point, we need to calculage this
            if max_queue:
                res = max(res, max_queue[0][0] + points[cur][0] + points[cur][1])

            diff = points[cur][1] - points[cur][0]
            while max_queue and max_queue[-1][0] < diff :
                max_queue.pop()

            max_queue.append((diff, cur))


        return res