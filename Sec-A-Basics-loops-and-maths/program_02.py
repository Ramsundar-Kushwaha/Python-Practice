## Print all even number between 1 and N

class EvenNumber:
    def __init__(self, num : int):
        self.num = num

    def printValues(self):
        for i in range(1, self.num + 1):
            if i % 2 == 0:
                print(i, end=" ")

E = EvenNumber(10)
E.printValues()