"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        
        l = len(intervals)
        if l == 0 or l == 1:
            return True
        interval = [(obj.start,obj.end) for obj in intervals]
        interval.sort()
        print(f"{interval=}")
        previ, prevj = interval[0]
        
        for i,j in interval[1:]:
            if i < prevj:
                return False
            previ, prevj = i,j
        return True