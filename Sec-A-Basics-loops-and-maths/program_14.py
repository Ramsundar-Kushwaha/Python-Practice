## LCM of two numbers

class LCM:
    def __init__(self, n1:int, n2:int):
        self.n1 = n1
        self.n2 = n2

    def getGCD(self,n1:int, n2:int)->int:
        a = n1 if n1 < n2 else n2
        b = n1 if n1 > n2 else n2

        if b == 0:
            return a

        while True:
            rem = a % b
            if rem == 0:
                break
            a = b
            b = rem
        return b
    
    def getLCM(self)->int:
        return (self.n1 * self.n2) // self.getGCD(self.n1, self.n2)

L = LCM(12, 18)
print(L.getLCM())