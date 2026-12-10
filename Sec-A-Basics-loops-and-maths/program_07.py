## Fibonacci series up to N terms

class Fibonaccie:
    def __init__(self, num : int):
        self.num = num

    def printValues(self)->int:
        a = 1
        b = 1

        print(a, b, end=" ")
        for i in range(3, self.num + 1):
            sum = a + b
            print(sum, end=" ")
            a = b
            b = sum
            

F = Fibonaccie(10)
F.printValues()