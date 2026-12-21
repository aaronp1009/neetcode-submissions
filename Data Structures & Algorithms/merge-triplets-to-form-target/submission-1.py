class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        # make a set to keep track of the good
        good = set()

        # iterate through each triplet
        for t in triplets:
            if t[0] > target[0] or t[1] > target[1] or t[2] > target[2]:
                continue # We can skip
            
            # Otherwise, we should check if this is a "good" triplet
            for i, v in enumerate(t):
                if v == target[i]:
                    good.add(i)
                # Otherwise, don't add
            
        return len(good) == 3 # Must be three for a good answer