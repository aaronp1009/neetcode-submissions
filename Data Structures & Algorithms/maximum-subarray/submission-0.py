class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # Set maxSum to the first one
        maxSum = nums[0]
        curSum = 0 # Set to 0 initially

        # Go through each number, this is Kadane's algorithm
        for n in nums:
            # Reset our curSum if it's negative
            if curSum < 0:
                curSum = 0
            # Now add our current number to the curSum
            curSum += n
            maxSum = max(maxSum, curSum) # We want to keep updating maxSum if our curSum is greater
        
        return maxSum # We found the size of the max subarray