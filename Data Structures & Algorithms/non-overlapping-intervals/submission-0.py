class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # sort by the start key O(nlogn)
        intervals.sort() # Should automatically do by start

        res = 0 # Counter to keep track
        prevEnd = intervals[0][1] # We know it will always have at least one interval

        for start, end in intervals[1:]: 
            # Check if the start is equal or greater than prevEnd
            if start >= prevEnd: # No overlap
                prevEnd = end
            else: # Overlap
                res += 1
                prevEnd = min(end, prevEnd) # Should be the minimum if there is overlap
        return res