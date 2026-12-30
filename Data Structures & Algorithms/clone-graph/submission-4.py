"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # Use a hashmap to point old to new
        oldToNew = {}

        def dfs(node):
            if node in oldToNew:
                return oldToNew[node] # This points original -> copy
            
            # There is no copy for this yet
            copy = Node(node.val)
            oldToNew[node] = copy

            # Now setup the copy's neighbors from the original
            for neighbor in node.neighbors:
                copy.neighbors.append(dfs(neighbor)) # Make copies of each neighbor
            # Now our copy is complete, we can return it
            return copy
        
        # Call this clone/dfs function
        return dfs(node) if node else None