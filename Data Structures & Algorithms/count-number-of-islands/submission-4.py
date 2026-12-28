class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # DFS solution is easiest
        visit = set() # (i, j) to keep track of the visited
        ROWS, COLS = len(grid), len(grid[0])
        islands = 0 # Track our island count

        def dfs(i, j):
            if i >= ROWS or j >= COLS or i < 0 or j < 0 or grid[i][j] == "0" or (i, j) in visit:
                return # No need to search if out of bounds, 0, or already visited
            
            # Otherwise, we know this is in bounds and a 1, we should search all directions and mark them as visited
            visit.add((i, j))
            dfs(i, j+1)
            dfs(i, j-1)
            dfs(i+1, j)
            dfs(i-1, j)
        
        # Loop through, and find a 1 then do DFS to get the whole land
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == "1" and (i, j) not in visit:
                    dfs(i, j)
                    islands += 1
        # All cells were checked or visited
        return islands