"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        events = []

        for interval in intervals:
            s = interval.start
            e = interval.end
            events.append( (s, 1))
            events.append( (e, -1)) 
        events.sort()

        current_rooms = 0
        max_rooms = 0

        for time, change in events:
            current_rooms += change
            max_rooms = max(max_rooms, current_rooms)
        
        return max_rooms