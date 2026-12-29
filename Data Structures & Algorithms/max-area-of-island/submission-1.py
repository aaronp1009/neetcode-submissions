class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # DFS solution, keep track of the visited
        visit = set() # (i, j)
        ROWS, COLS = len(grid), len(grid[0])
        maxArea = 0 # Default will be 0

        # This will get the area of the island by searching all surrounding 1s
        def dfs(i, j):
            # Check out of bounds, not an island part, or already visited
            if i >= ROWS or j >= COLS or i < 0 or j < 0 or grid[i][j] == 0 or (i, j) in visit:
                return 0 # No area to count for this

            # Add this position to our visited
            visit.add((i, j))
            # So now we know this IS an island part, search up, down, left, and right
            totalArea = 1 + dfs(i, j+1) + dfs(i, j-1) + dfs(i+1, j) + dfs(i-1, j)
            return totalArea

        # Now loop through every index and count the max area for every 1
        # don't want to go to visited parts
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1 and (i, j) not in visit:
                    maxArea = max(maxArea, dfs(i, j)) # Store the max
        
        # Our maxArea should have the answer
        return maxArea