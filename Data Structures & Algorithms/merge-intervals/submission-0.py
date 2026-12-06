class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])

        res = [intervals[0]]

        for i in range(1, len(intervals)):
            start, end = intervals[i][0], intervals[i][1]
            last_start, last_end = res[-1][0], res[-1][1]
            if last_end < start:
                res.append([start, end])
            else:
                res[-1] = ([last_start, max(last_end, end)])
        
        return res