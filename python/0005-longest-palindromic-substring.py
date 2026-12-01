"""
5. Longest Palindromic Substring · https://leetcode.com/problems/longest-palindromic-substring/
2026-11-20 · 30m · skeleton: sliding-window
O(n^2) time / O(n) space — Sliding window makes sense for the contiguous problem and at each point we can expand out
"""

class Solution:
    def longestPalindrome(self, s: str) -> str:

        #Instead of closing in what if we expand outwards?
        def find_max_palindrome(left, right):
            #So we expand
            while left >= 0 and right < len(s) and s[left] == s[right]:

                left-=1
                right+=1

            return (left+1, right-1)

        res = s[0]
        for i in range(len(s)):

            #odd
            l, r = find_max_palindrome(i,i)
            if len(res) < (r-l)+1:
                res = s[l:r+1]

            #even
            l, r = find_max_palindrome(i,i+1)
            if len(res) < (r-l)+1:
                res = s[l:r+1]


        return res            

            

        