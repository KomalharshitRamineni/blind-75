"""
57. Insert Interval · https://leetcode.com/problems/insert-interval/
2026-11-21 · 30m · skeleton: intervals
O(n) time / O(n) space — We add our new interval and then we can handle merging intervals
"""


class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:

        # inserted = []
        # added = False

        # for start, end in intervals:
        #     if newInterval[0] < start and not added:
        #         inserted.append(newInterval)
        #         inserted.append([start, end])
        #         added = True
        #     else:
        #         inserted.append([start, end])

        # if not added:
        #     inserted.append(newInterval)
        
        inserted = False

        for i in range(len(intervals)):
            if newInterval[0] < intervals[i][0]:
                intervals.insert(i, newInterval)
                inserted = True
                break

        if not inserted:
            intervals.append(newInterval)



        res = []

        for start, end in intervals:
            if not res:
                res.append([start,end])
            else:

                #Now otherwise we check if adding this we can merge
                prevStart, prevEnd = res[-1]
                if start >= prevStart and start <= prevEnd:
                    #We have an overlap
                    res[-1][1] = max(prevEnd, end)
                else:
                    #If no overlap then we just add
                    res.append([start, end])
                

        return res


