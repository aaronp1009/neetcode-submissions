class Solution:
    def mostBooked(self, n: int, meetings: List[List[int]]) -> int:
        # One heap solution

        # First sort the meetings by start time
        meetings.sort()
        available = [] # Will be our available min heap, (endTime, room)
        count = [0] * n

        # Add to our available heap, make all endTimes 0 to show they are available:
        for i in range(n):
            heapq.heappush(available, (0, i))
        

        # Run simulation now
        for start, end in meetings:
            while available and available[0][0] < start:
                end_time, room = heapq.heappop(available) # Get the available room
                heapq.heappush(available, (start, room))
            # Remove from available and add the new end_time for the room
            end_time, room = heapq.heappop(available)
            heapq.heappush(available, (end_time + (end-start), room))
            count[room] += 1

        return count.index(max(count)) # The index where the count is max since answer is max count