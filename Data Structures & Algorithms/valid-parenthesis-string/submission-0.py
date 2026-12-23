class Solution:
    def checkValidString(self, s: str) -> bool:
        leftMin, leftMax = 0, 0

        for c in s:
            if c == "(":
                leftMin, leftMax = leftMin + 1, leftMax + 1
            elif c == ")":
                leftMin, leftMax = leftMin - 1, leftMax - 1
            else:
                # Wildcard case
                leftMin, leftMax = leftMin - 1, leftMax + 1
            if leftMax < 0:
                return False # This case means it can never work
            if leftMin < 0:
                leftMin = 0 # Need this to reset
        return leftMin == 0