## Print all numbers from 1 to N

class NaturalNumber:
    def __init__(self, num: int):
        self.num = num

    def print_values(self):
        for i in range(1, self.num + 1):
            print(i, end=" ")

N = NaturalNumber(5)
N.print_values()