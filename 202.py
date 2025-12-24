class Solution:
    def getSumSqaures(self, n: int) -> int:
        s = 0
        while n >= 10:
            s += (n % 10) ** 2
            n = n // 10
        s+= (n % 10) ** 2
        return s

    def isHappy(self, n: int) -> bool:
        sq = []
        while True:
            n = self.getSumSqaures(n)
            if n in sq:
                return False
            if n == 1:
                return True
            else:
                sq.append(n)
        