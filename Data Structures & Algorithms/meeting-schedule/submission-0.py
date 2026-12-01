"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals = sorted(intervals, key=lambda interval:interval.start)
        
        endTime = 0

        for interval in intervals:
            if interval.start < endTime:
                return False
            endTime = interval.end

        return True