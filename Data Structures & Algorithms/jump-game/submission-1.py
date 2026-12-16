class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # Moving the goal closer to us "move the goal post closer"
        goal = len(nums)-1

        # Loop in reverse
        for i in range(len(nums)-1, -1, -1):
            if i + nums[i] >= goal:
                goal = i # We can move the goal closer
        
        return goal == 0 # This means we reached our beginning index