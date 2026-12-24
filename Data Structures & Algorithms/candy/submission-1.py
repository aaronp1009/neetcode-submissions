class Solution:
    def candy(self, ratings: List[int]) -> int:
        # Greedy two pass is easiest
        candies = [1] * len(ratings) # Set each child to have 1 candy from the beginning

        # Go left to right, we start at index 1 since we want to compare left
        for i in range(1, len(ratings)):
            if ratings[i-1] < ratings[i]:
                candies[i] = candies[i-1] + 1 # Take the previous and set our current to +1 of it
        
        # Go right to left, we will start at len(ratings)-2 since we want to compare right
        for i in range(len(ratings)-2, -1, -1):
            if ratings[i] > ratings[i+1]:
                candies[i] = max(candies[i], candies[i+1] + 1)
        
        # Now sum it all up
        return sum(candies)