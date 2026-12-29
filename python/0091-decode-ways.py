"""
91. Decode Ways · https://leetcode.com/problems/decode-ways/
2026-12-28 · 30m · skeleton: dp-topdown
O(n) time / O(n) space — Solving each sub problem once where number of subproblems is length of input s
"""


class Solution:
    def numDecodings(self, s: str) -> int:
        
        def dp(i, cache):

            if i in cache:
                return cache[i]

            if i == len(s):
                return 1

            if ord(s[i]) == ord('0'):
                return 0

            D1 = dp(i+1, cache)
   
            if (i <= len(s) - 2):

                s1 = 9 - (ord('9') - ord(s[i]))
                s2 = 9 - (ord('9') - ord(s[i+1]))
                value = s1*10 + s2

                if value <= 26:
                    D2 = dp(i+2, cache)
                    D1 += D2

            cache[i] = D1
            return cache[i]
        
        return dp(0, {})

