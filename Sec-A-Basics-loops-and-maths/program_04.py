## Sum of first N natural number

class SumOfFirstNaturalNumber:
    def __init__(self, num : int):
        self.num = num

    def getSum(self):
        """
        This function prints the
        sum of N natural numbers
        """
        sum = 0
        for i in range(1, self.num + 1):
            sum += i


        return sum

S = SumOfFirstNaturalNumber(5)
print(S.getSum(), S.getSum.__doc__)