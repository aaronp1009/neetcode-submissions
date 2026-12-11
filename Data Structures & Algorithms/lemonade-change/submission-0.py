class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        five, ten = 0, 0
        for b in bills:
            if b == 5:
                five += 1
            elif b == 10:
                # We need to give back 5, increment our ten
                five, ten = five - 1, ten + 1
            # Next two deal with b == 20
            elif ten > 0:
                # We need to give 15
                five, ten = five - 1, ten - 1
            else:
                five -= 3

            # Since we are subtracting from fives without checking, verify
            # it is not negative, if so instantly return false
            if five < 0:
                return False
        return True # We could do all transactions 