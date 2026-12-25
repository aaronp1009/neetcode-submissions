class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        # DFS solution, create a set for visited
        visit = set()
        ROWS, COLS = len(grid), len(grid[0]) # Number of rows and columns

        def dfs(i, j):
            # Base case, check out of bounds or if i, j is 0 which is water
            if (i >= ROWS or j >= COLS or
                i < 0 or j < 0 or grid[i][j] == 0):
                return 1
            elif (i, j) in visit: # Second base case, we don't want to count it
                return 0
            
            # add this to our visit set
            visit.add((i, j))

            # Now search all directions since we know i, j is an island piece
            perim = dfs(i, j+1) + dfs(i, j-1) + dfs (i-1, j) + dfs(i+1, j)
        
            return perim # Return the total perimeter
        
        # Before calling, we need to find our island piece which is guaranteed
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 1:
                    return dfs(i, j)
        