"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # Create a start and end array where we sort each
        start = sorted([i.start for i in intervals])
        end = sorted([i.end for i in intervals])

        res, count = 0, 0

        s, e = 0, 0 # Our two pointers

        while s < len(intervals):
            if start[s] < end[e]:
                # We found a start time and have not ended anything yet
                s += 1
                count += 1
            else:
                # We found a meeting was ending or start of one equaled end of another, non-overlap
                e += 1
                count -= 1
            res = max(res, count) # Only store the result of count if it's our new max
        
        return res