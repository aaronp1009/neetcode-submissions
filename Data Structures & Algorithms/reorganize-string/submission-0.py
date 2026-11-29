class Solution:
    def reorganizeString(self, s: str) -> str:
        # Create a count hashmap of the current string
        count = Counter(s)
        # Create a max heap with these counts
        # First value is count for the builtin heapify
        maxHeap = [[-cnt, char] for char, cnt in count.items()]
        # Create the max heap now that we made it negative. Python is minheap by default
        heapq.heapify(maxHeap)

        prev = None # Keep track of previous value so we don't re-use it
        res = ""

        while maxHeap or prev:
            if prev and not maxHeap:
                return ""

            cnt, char = heapq.heappop(maxHeap)
            res += char
            cnt += 1 # Increment since python has a built-in minHeap and we're doing maxHeap

            if prev: # Avoiding adding null to our heap, our prev should not be overwritten
                heapq.heappush(maxHeap, prev)
                prev = None

            # Only set the previous if count is not 0
            if cnt != 0:
                prev = [cnt, char]
        return res
            