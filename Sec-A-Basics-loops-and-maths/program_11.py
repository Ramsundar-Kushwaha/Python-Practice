## Sum of digits of a number

class SumOfDigits:
    def __init__(self, num : int):
        self.num = num

    def __getDigits(self)->int:
        """
        get the last digit
        """
        rem = self.num % 10
        self.num //= 10
        return rem

    def getSum(self)->int:
        """
        get digits sum
        """
        sum = 0
        while(self.num > 0):
            sum += self.__getDigits()

        return sum

S = SumOfDigits(123)
print(S.getSum())