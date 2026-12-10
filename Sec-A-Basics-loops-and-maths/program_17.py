## Decimal to binary conversion

class DToB:
    def getBinary(self, num:int)->str:
        ans = ""

        while num > 0:
            ans += str(num % 2)
            num //= 2

        ans += str(num)

        return ans[::-1]

D = DToB()
print(D.getBinary(2))