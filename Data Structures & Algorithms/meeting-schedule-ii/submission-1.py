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
            # append start as a tuple of s, 1 meeting room needed and
            # append end as a tuple of e, -1 meeting tooms needed
            events.append( (s, 1) )
            events.append( (e, -1)) 
        
        #sort the events which will follow s and e

        events.sort()

        # go along events and keep track of current rooms and max

        max_rooms = 0 
        current_rooms = 0

        for event, change in events:
            current_rooms += change

            max_rooms = max(max_rooms, current_rooms)

        return max_rooms