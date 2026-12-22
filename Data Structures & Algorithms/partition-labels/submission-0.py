class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        # Create the last index hashmap
        lastIndex = {} # Char : LastIndex
        # Use enumerate for convenience
        for i, c in enumerate(s):
            lastIndex[c] = i # The last will overwrite anything as we go
        
        res = [] # Store our sizes of each partition
        size, end = 0, 0 # Start at 0
        for i, c in enumerate(s):
            # Increase our size
            size += 1
            end = max(end, lastIndex[c]) # Update our end constantly if needed
            if i == end: # We found a valid smallest partition
                res.append(size)
                # Make our size back to 0
                size = 0
        
        # res should have it
        return res