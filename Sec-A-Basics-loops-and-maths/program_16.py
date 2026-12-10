## Power of a number without ** operator

class Power:
    def getPower(self, num:int, pow:int)->int:
        ans = num
        for i in range(1, pow):
            ans *= num

        return ans

P = Power()
print(P.getPower(4, 3))