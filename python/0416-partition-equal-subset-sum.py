"""
416. Partition Equal Subset Sum · https://leetcode.com/problems/partition-equal-subset-sum/
2026-12-02 · 30m · skeleton: 2d-dp
O(n*target) time / O(target) space — Each number is tried against every reachable sum up to target
"""

class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        
        if sum(nums) % 2 == 1:
            return False

        target = sum(nums) / 2

        sums = set()
        sums.add(0)

        for i in range(len(nums)):
            toAdd = set()
            for elm in sums:
                #Same thing we either add or we dont
                if elm + nums[i] <= target:
                    toAdd.add(elm + nums[i])
            
            sums = sums.union(toAdd)
            if target in sums:
                return True


        return False
                

        # def dfs(index, total, cache):

        #     if (index, total) in cache:
        #         return cache[(index, total)]

        #     if index >= len(nums):
        #         return False
        #     if total == target:
        #         return True

        #     include = dfs(index+1, total - nums[index], cache)
        #     exclude = dfs(index+1, total, cache)

        #     cache[(index, total)] = include or exclude
        #     return cache[(index, total)]


        # return dfs(0, sum(nums), {})