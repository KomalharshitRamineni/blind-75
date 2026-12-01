"""
735. Asteroid Collision · https://leetcode.com/problems/asteroid-collision/
2026-11-21 · 21m · skeleton: stack
O(n) time / O(n) space — Worst case no collisions occur so input is output
"""


class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:

        stack = []

        for asteroid in asteroids:

            explode = False

            while stack and stack[-1] >=0 and asteroid < 0:           #So top of stack is positive and new item is negative
                if abs(stack[-1]) < abs(asteroid):
                    stack.pop()
                    #Want to add new
                elif abs(stack[-1]) > abs(asteroid):
                    explode = True
                    break
                else:
                    #dont want to add new
                    explode = True
                    stack.pop()
                    break
    
            if not explode:
                stack.append(asteroid)

        return stack

