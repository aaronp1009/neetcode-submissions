class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # BFS but we would start from the rotten fruit
        ROWS, COLS = len(grid), len(grid[0])
        q = deque() # For BFS, it is a list structure
        fresh = 0 # Keep track of fresh

        def addCell(i, j):
            nonlocal fresh
            # Check if out of bounds, is an empty cell, or is already visited (marked 0)
            if i >= ROWS or j >= COLS or i < 0 or j < 0 or grid[i][j] == 0:
                # return, do nothing
                return
            
            # We know it is a fresh fruit, add to our queue and mark as visited
            q.append((i, j))
            grid[i][j] = 0
            fresh -= 1
            return

        
        # Find the rotten fruit, and add to our queue
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 2:
                    # Add this to our queue
                    q.append((i, j))
                    grid[i][j] = 0 # We may not need this, we can actually mark that cell as 0
                elif grid[i][j] == 1:
                    fresh += 1
        
        # Go through our queue and search with BFS
        minutes = 0
        while q and fresh > 0:
            for _ in range(len(q)):
                r, c = q.popleft()
                # Search up, down, left, right
                addCell(r + 1, c)
                addCell(r - 1, c)
                addCell(r, c + 1)
                addCell(r, c - 1)
            minutes += 1 # Increment our minutes
        
        return minutes if fresh == 0 else -1