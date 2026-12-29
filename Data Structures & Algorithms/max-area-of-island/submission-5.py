class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # DFS solution, keep track of the visited
        ROWS, COLS = len(grid), len(grid[0])
        maxArea = 0 # Default will be 0

        # This will get the area of the island by searching all surrounding 1s
        def dfs(i, j):
            # Check out of bounds, not an island part, or already visited
            if i >= ROWS or j >= COLS or i < 0 or j < 0 or grid[i][j] == 0:
                return 0 # No area to count for this

            # Mark this to 0 since we know it is a 1, so we don't visit it again
            grid[i][j] = 0
            # So now we know this IS an island part, search up, down, left, and right
            totalArea = 1 + dfs(i, j+1) + dfs(i, j-1) + dfs(i+1, j) + dfs(i-1, j)
            return totalArea

        # Now loop through every index and count the max area for every 1
        # don't want to go to visited parts
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    maxArea = max(maxArea, dfs(i, j)) # Store the max
        
        # Our maxArea should have the answer
        return maxArea