"""
2762. Continuous Subarrays · https://leetcode.com/problems/continuous-subarrays/
2026-12-03 · 30m · skeleton: monotonic-deque
O(n) time / O(n) space - We loop through input and maintain min and max at each point
"""


from collections import deque

class Solution:
    def continuousSubarrays(self, nums: List[int]) -> int:
        

        """
        nums = [5, 4, 2, 4]
                L, R        1
                L, _, R     1
                _, L, R     2    
                _, L, _, R  3
                _, _, L, R  4 
                _, _, _, LR
        
                We add the length which is 4 + 4 = 8
        """


        minQueue = deque()  #Strictly increasing
        maxQueue = deque()  #Strictly decreasing

        left = 0


        count = 0

        for right in range(len(nums)):

            while minQueue and nums[right] < nums[minQueue[-1]]:
                minQueue.pop()
            minQueue.append(right)

            while maxQueue and nums[right] > nums[maxQueue[-1]]:
                maxQueue.pop()
            maxQueue.append(right)

            #Now that we have the two queues we are tracking the min and max we have seens sof ar

            while abs(nums[minQueue[0]] - nums[maxQueue[0]]) > 2:

                if minQueue[0] == left:
                    minQueue.popleft()
                if maxQueue[0] == left:
                    maxQueue.popleft() 

                left += 1

            #Whatever window we are left with, thats the suba rarys we count as its contiguous and we iterate and coutn through all
            count += (right - left)  +1

        return count

