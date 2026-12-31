"""
252. Meeting Rooms · https://neetcode.io/problems/meeting-schedule/question
2026-12-30 · 10m · skeleton: Intervals
O(nlogn) time / O(n) space — Sorting plus storing list
"""

"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:


        interval_list = []
        for interval in intervals:
            interval_list.append((interval.start, interval.end))

        if not interval_list:
            return True

        interval_list.sort()

        prev_s, prev_e = interval_list[0]

        for i in range(1, len(interval_list)):
            cur_s, cur_e = interval_list[i]
            if prev_e > cur_s:
                return False

            prev_s, prev_e = cur_s, cur_e

        return True
