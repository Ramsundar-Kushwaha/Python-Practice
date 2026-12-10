## Factorial of a number

class Factorial:
    def __init__(self, num : int):
        self.num = num

    def get_factorial(self):
        """
        DOC string

        this function prints the
        factorial of a given number
        """
        fact = 1
        for i in range(1, self.num + 1):
            fact *= i

        return fact

F = Factorial(5)
print(F.get_factorial())