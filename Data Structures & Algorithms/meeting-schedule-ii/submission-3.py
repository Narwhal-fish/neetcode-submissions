"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals = sorted(intervals, key=lambda interval:interval.start)

        room = []

        for interval in intervals:
            if room and room[0] <= interval.start:
                heapq.heappop(room)

            heapq.heappush(room, interval.end)

        return len(room)