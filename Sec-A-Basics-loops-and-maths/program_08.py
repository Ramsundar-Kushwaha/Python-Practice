## Reverse digits of a number

class ReverseDigit:
    def __init__(self, num : int):
        self.num = num

    def reverse_digit(self)->int:
        """
        this function reverse the
        digits of given number
        """
        sum = 0
        while self.num > 0:
            rem = self.num % 10
            sum = (sum * 10) + rem
            self.num //= 10

        return sum

R = ReverseDigit(42434)
print(R.reverse_digit())