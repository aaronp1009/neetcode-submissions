class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize:
            return False # Impossible to break into groupSize groups
        
        count = {}
        for n in hand:
            count[n] = 1 + count.get(n, 0) # Create the hashmap, default value for first entry
        
        minH = list(count.keys())
        heapq.heapify(minH)
        while minH:
            first = minH[0] # Take the top value

            for i in range(first, first + groupSize):
                if i not in count:
                    return False # Did not find the consecutive number
                
                count[i] -= 1
                if count[i] == 0:
                    # First check if it is our min, if not, we are creating gaps
                    if i != minH[0]:
                        return False
                    heapq.heappop(minH)
        # We were able to go all the way through, return True
        return True