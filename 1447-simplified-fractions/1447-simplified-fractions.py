class Solution:
    def simplifiedFractions(self, n):
        a = []
        for i in range(2, n + 1):
            for j in range(1, i):
                if self.gcd(i, j) == 1:
                    a.append(str(j) + "/" + str(i))
        return a
    def gcd(self, a, b):
        while b:
            a, b = b, a % b
        return a