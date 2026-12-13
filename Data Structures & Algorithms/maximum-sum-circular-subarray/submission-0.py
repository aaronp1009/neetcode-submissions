class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        globMax, globMin = nums[0], nums[0]
        curMax, curMin = 0, 0
        total = 0

        for n in nums:
            curMax = max(curMax + n, n) # Either add the new one or check if current n is larger
            curMin = min(curMin + n, n) # Either add the new one or check if current is smaller
            total += n # Keep track of total
            globMax = max(globMax, curMax) # Update global max
            globMin = min(globMin, curMin) # Update global min

        # return needs to account for when globMax is negative
        return max(globMax, total - globMin) if globMax > 0 else globMax