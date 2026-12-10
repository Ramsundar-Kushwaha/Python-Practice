class GCDOfTwoNumber:
    def __init__(self, num_1: int, num_2 : int):
        self.n1 = num_1
        self.n2 = num_2

    def getGCD(self)->int:
        a = self.n1 if self.n1 < self.n2 else self.n2
        b = self.n1 if self.n1 > self.n2 else self.n2

        if b == 0:
            return a

        while True:
            rem = a % b
            if rem == 0:
                break
            a = b
            b = rem
        return b

G = GCDOfTwoNumber(480, 348)
print(G.getGCD())