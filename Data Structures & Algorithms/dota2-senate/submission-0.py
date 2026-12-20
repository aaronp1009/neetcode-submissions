class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        # convert to a list
        senate = list(senate)
        # Two queues
        D, R = deque(), deque()

        # Setup the queues
        for i, c in enumerate(senate):
            if c == "R":
                R.append(i)
            else:
                D.append(i)

        # go through each now for simulation.
        while D and R:
            dTurn = D.popleft()
            rTurn = R.popleft()

            if rTurn < dTurn: # R comes first
                # R would cancel D and get added back
                R.append(dTurn + len(senate))
            else:
                D.append(rTurn + len(senate))

        return "Radiant" if R else "Dire"