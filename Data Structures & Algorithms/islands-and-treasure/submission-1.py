class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # We will use BFS
        ROWS, COLS = len(grid), len(grid[0])
        q = deque() # Will add the gates/treasure in here
        visit = set() # Need visit set since we cannot modify grid (need to return it)

        def addRoom(i, j):
            # Check out of bounds, wall/water, and in visit set
            if i >= ROWS or j >= COLS or i < 0 or j < 0 or grid[i][j] == -1 or (i, j) in visit:
                return
            
            # Otherwise, it is a valid room we can add to our queue
            q.append((i, j))
            # Mark as visit
            visit.add((i, j))
            return

        # Add the treasure rooms to our queue, BFS will go 
        # from treasure rooms to other rooms
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 0:
                    q.append((i, j))
                    visit.add((i, j))
        
        # Now go through the treasure in the queue and BFS
        dist = 0
        while q:
            for i in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = dist # We start at 0 and go outwards
                addRoom(r + 1, c)
                addRoom(r - 1, c)
                addRoom(r, c + 1)
                addRoom(r, c - 1)
            dist += 1 # Each time we pop, we are doing a new BFS layer



