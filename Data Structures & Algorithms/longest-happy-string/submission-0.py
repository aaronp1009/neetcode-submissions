class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        res = ""
        maxHeap = []
        # Add all char counts to the heap
        for count, char in [(-a, "a"), (-b, "b"), (-c, "c")]:
            if count != 0:
                heapq.heappush(maxHeap, (count, char)) # We already made it negative
        
        while maxHeap: # Keep going while characters in the max heap
            count, char = heapq.heappop(maxHeap)
            # Make sure at least 2 characters, this is also a short-circuit eval
            if len(res) > 1 and res[-1] == res[-2] == char:
                if not maxHeap:
                    break
                # Append the second largest count since first can't be appended
                count2, char2 = heapq.heappop(maxHeap)
                res += char2
                count2 += 1 # This is the same as decreasing since we are simulating maxHeap with minHeap
                if count2: # We don't want to add 0
                    heapq.heappush(maxHeap, (count2, char2))
            else:
                # Case where we don't have 2 in a row, so we can add it
                res += char
                count += 1

            # Add back our letter only if the count didn't decrement to 0
            if count:
                heapq.heappush(maxHeap, (count, char))
        return res