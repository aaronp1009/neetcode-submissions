class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        maxProfit = [] #only projects we can afford
        minCapital = [(c, p) for c, p in zip(capital, profits)] # Combine the two arrays into arrays

        # heapify it, minheap by default
        heapq.heapify(minCapital)

        for i in range(k):

            while minCapital and minCapital[0][0] <= w:
                c, p = heapq.heappop(minCapital)
                heapq.heappush(maxProfit, -1 * p) # Need to make it a maxHeap


            # Can't pop from an empty heap
            if not maxProfit:
                break
            
            w += -1 * heapq.heappop(maxProfit)
        return w
