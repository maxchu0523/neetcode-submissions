"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
from functools import cmp_to_key
class Solution:

    

    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        def compare(a, b):
            return a.start - b.start

        sorted_intervals = sorted(intervals, key = cmp_to_key(compare))
        pq = [] 
        res = 0
        for interval in sorted_intervals:
            while pq and pq[0] <= interval.start:
                heapq.heappop(pq)
            heapq.heappush(pq, interval.end)
            res = max(res, len(pq))
        return res