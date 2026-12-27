class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        delta = defaultdict(int) # Judge has to have n-1 - 0 trust, Rule 2 - Rule 1, incoming - outgoing

        # loop through source and destination
        for src, dest in trust:
            # outgoing
            delta[src] -= 1
            # incoming
            delta[dest] += 1

        for i in range(1, n+1):
            if delta[i] == n-1:
                return i
        
        return -1
