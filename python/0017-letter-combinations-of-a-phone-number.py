"""
17. Letter Combinations of a Phone Number · https://leetcode.com/problems/letter-combinations-of-a-phone-number/
2026-12-10 · 10m · skeleton: backtracking
O(4^{n}) time / O(n * 4^{n}) space — The number of combinations as well as the operater to create new string which is why space is that
"""


class Solution:
    def letterCombinations(self, digits: str) -> list[str]:

        key = {'2': ['a', 'b', 'c'],
                '3': ['d', 'e', 'f'],
                '4': ['g', 'h', 'i'],
                '5': ['j', 'k', 'l'],
                '6': ['m', 'n', 'o'],
                '7': ['p', 'q', 'r', 's'],
                '8': ['t', 'u', 'v'],
                '9': ['w', 'x', 'y', 'z']}
        
        res = []

        def dfs(index, start):

            if index == len(digits):
                res.append(start)
                return

            for letter in key[digits[index]]:
                dfs(index+1, start + letter)

        dfs(0, "")
        return res

