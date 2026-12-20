"""
1248. Count Number of Nice Subarrays · https://leetcode.com/problems/count-number-of-nice-subarrays/
2026-12-20 · 25m · skeleton: sliding-window
O(n) time / O(n) space - Working through and updating our count based off of 
"""


from collections import deque

class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        
        
        left = 0
        queue = deque()
        out = 0

        for right in range(len(nums)):

            if nums[right] % 2 == 1:
                queue.append(right)

            odd_cnt = len(queue)

            if odd_cnt > k:
                left = queue.popleft() + 1
                out += (queue[0] - left) + 1

            if odd_cnt == k:
                out += (queue[0] - left) + 1
 
            else:
                continue

        return out


            

