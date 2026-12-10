## Count number of digits in a number

class DigitCounts:
    def __init__(self, num:int)->int:
        self.num = num

    def getCount(self):
        if self.num == 0:
            return 1
        
        count = 0
        while(self.num > 0):
            self.num //= 10
            count += 1

        return count

D = DigitCounts(123423423)
print(D.getCount())