class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # sort the intervals, either lambda function or sorted
        intervals = sorted(intervals) # Automatically sorts by start
        output = [intervals[0]] # We know the length will be at least 1

        for start, end in intervals[1:]: # Start after
            lastEnd = output[-1][1] # This gets the end of output and the end

            if start <= lastEnd: # We have overlap
                # Set the end to the largest of the two
                output[-1][1] = max(end, lastEnd)
            else:
                # No overlap, just add out current interval
                output.append([start, end])
        
        # When loop finishes, output is there
        return output
