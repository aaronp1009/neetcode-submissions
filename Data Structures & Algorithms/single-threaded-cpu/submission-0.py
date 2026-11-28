class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        # For each task, add the original index since we will put this in our result
        for i in range(len(tasks)):
            tasks[i].append(i)
        
        # now sort it by the first index within each list/task
        tasks.sort(key=lambda t: t[0])

        # take account result and use minHeap to get smallest enqueueTime
        res, minHeap = [], []
        i, time = 0, tasks[0][0]

        while minHeap or i < len(tasks):
            # Compare with the enqueue time to know if available
            while i < len(tasks) and time >= tasks[i][0]:
                # We don't need to add enqueue time to our minHeap
                heapq.heappush(minHeap, [tasks[i][1], tasks[i][2]])
                i += 1
            
            if not minHeap:
                time = tasks[i][0] # Skip to the enqueue time
            else:
                procTime, index = heapq.heappop(minHeap) # Gets the smallest due to nature of heap
                time += procTime
                res.append(index) # This is our index to add to return the order
        return res
