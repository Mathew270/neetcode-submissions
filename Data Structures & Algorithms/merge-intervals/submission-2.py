class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res = []
        intervals.sort(key=lambda x: x[0])
        curr = intervals[0]

        for i in range(1, len(intervals)):
            if intervals[i][0] <= curr[1]:   #overlap
                curr = [curr[0], max(curr[1], intervals[i][1])]

            else:
                res.append(curr)
                curr = intervals[i]

        res.append(curr)
        return res