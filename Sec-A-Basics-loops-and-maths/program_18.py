## Binary to decimal conversion

class BToD:
    def getDecimal(self, binary:str)->int:
        ans = 0
        p = len(binary) - 1

        for bit in binary:
            if bit == '1':
                ans = ans + 2**p
            p -= 1

        return ans

B = BToD()
print(B.getDecimal("01101")) # 13
    