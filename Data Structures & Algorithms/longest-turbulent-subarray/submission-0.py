class Solution:
    def maxTurbulenceSize(self, arr: List[int]) -> int:
        # A mixture of Kadane's and sliding window
        l, r = 0, 1
        res, prev = 1, ""  # Single value will be in the array at least

        while r < len(arr):
            if arr[r - 1] > arr[r] and prev != ">":
                res = max(res, r - l + 1)
                r += 1
                prev = ">"
            elif arr[r - 1] < arr[r] and prev != "<":
                res = max(res, r - l + 1)
                r += 1
                prev = "<"
            else: # Equal sign
                r = r + 1 if arr[r] == arr[r - 1] else r
                l = r - 1
                prev = "" # Doesn't matter since we only check < or >

        return res