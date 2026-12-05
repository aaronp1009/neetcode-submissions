class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        # store res
        res = []

        for i in range(len(intervals)):
            # Check if new interval end is before start
            if newInterval[1] < intervals[i][0]:
                # we can just insert, no overlap
                res.append(newInterval)
                return res + intervals[i:] # Add this to the remaining
            elif newInterval[0] > intervals[i][1]:
                res.append(intervals[i]) # Add to our result, the new is too large so current is good
            else:
                # this is the overlap case, no appending yet since this interval could be expanded
                newInterval = [min(newInterval[0], intervals[i][0]), max(newInterval[1], intervals[i][1])]

        # the new interval went through the entire intervals
        res.append(newInterval)

        return res
                