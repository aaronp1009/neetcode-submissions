class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        # Let us sort the trips but sort by the start in [numPassengers, start, end]
        trips.sort(key = lambda t: t[1])

        minHeap = [] # Will hold a pair of [end, numPassengers]
        curPass = 0

        # Now go through each trip
        for numPass, start, end in trips: # Each trip is [numPass, start, end]
            while minHeap and minHeap[0][0] <= start: # This means there is a trip that has ended
                curPass -= heapq.heappop(minHeap)[1] # Since our minHeap is [end, numPassengers], [1]
            
            curPass += numPass # add our passengers from this iteration now
            if curPass > capacity:
                return False
            
            # Add this to our minHeap again
            heapq.heappush(minHeap, [end, numPass])

        return True