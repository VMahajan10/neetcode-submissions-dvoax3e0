"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        starts = sorted(interval.start for interval in intervals)

        ends = sorted(interval.end for interval in intervals)

        active_rooms = 0 

        max_rooms = 0 

        end_index = 0 

        for start in starts:
            while end_index < len(ends) and ends[end_index] <= start:
                active_rooms -= 1 

                end_index += 1

            active_rooms += 1 

            max_rooms = max(max_rooms, active_rooms)

        return max_rooms

