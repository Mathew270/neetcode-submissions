"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

"""
if overlap:
    rooms += 1
    push

if noverlap:
    pop
    push
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals or len(intervals) == 0:
            return 0

        intervals.sort(key=lambda x : x.start)
        rooms = 1
        heap = [intervals[0].end]

        for i in range(1, len(intervals)):
            if intervals[i].start < heap[0]:  # if overlap
                rooms += 1

            else:
                heapq.heappop(heap)

            heapq.heappush(heap, intervals[i].end)

        return rooms


