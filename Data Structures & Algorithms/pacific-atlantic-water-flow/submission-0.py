class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # DFS solution
        ROWS, COLS = len(heights), len(heights[0])
        pac, atl = set(), set() # Two sets to mark paths from pac to atl, and atl to pac

        # Our dfs function will be passed in the set so we know which one to add to
        def dfs(r, c, visit, prevHeight):
            if ((r, c) in visit or r < 0 or c < 0 or r >= ROWS or c >= COLS or 
                heights[r][c] < prevHeight):
                return # Do nothing
            
            # Otherwise, add to the specifiv visit set and search all four directions
            visit.add((r, c))
            dfs(r+1, c, visit, heights[r][c])
            dfs(r-1, c, visit, heights[r][c])
            dfs(r, c+1, visit, heights[r][c])
            dfs(r, c-1, visit, heights[r][c])
            # Base case will reach, no need for return
        
        for c in range(COLS): # In terms of columns, the first column is pacific, last column is atlantic
            dfs(0, c, pac, heights[0][c])
            dfs(ROWS - 1, c, atl, heights[ROWS-1][c])
        
        for r in range(ROWS): # In terms of rows, the first row is pacific, last row is atlantic
            dfs(r, 0, pac, heights[r][0])
            dfs(r, COLS-1, atl, heights[r][COLS-1])
        
        # Now that each have been marked, make our final result
        res = []
        for r in range(ROWS):
            for c in range(COLS):
                if (r, c) in pac and (r, c) in atl: # Needs to be both to know which one connects
                    res.append([r, c])
        # Result has all possible spots
        return res