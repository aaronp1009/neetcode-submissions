class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visit = set() # Store the (i, j) in here
        ROWS, COLS = len(grid), len(grid[0])
        islands = 0

        def dfs(i, j):
            # Base case, out of bounds or we reach water and  visited yet
            if i >= ROWS or j >= COLS or i < 0 or j < 0 or grid[i][j] == "0" or (i, j) in visit:
                return
            
            # Otherwise, we know it is a "1" so we should keep visiting more
            visit.add((i, j))
            dfs(i, j+1)
            dfs(i, j-1)
            dfs(i+1, j)
            dfs(i-1, j)
            return 1
        
        # now loop through
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == "1" and (i, j) not in visit:
                    islands += dfs(i, j)
        return islands