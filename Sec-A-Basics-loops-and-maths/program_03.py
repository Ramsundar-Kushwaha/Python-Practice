## Print all odd number between 1 and N

class OddNumber:
    def __init__(self, num : int):
        self.num = num

    def printValues(self):
        for i in range(1, self.num + 1, 2):
            print(i, end=" ")


O = OddNumber(10)
O.printValues()