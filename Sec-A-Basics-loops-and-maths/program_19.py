## Count even and odd digits in a number

class CountEvenOdd:
    def getAll(self, num:int)->None:
        even = 0
        odd = 0
        for i in range(num + 1):
            if i % 2 == 0:
                even += 1
            else:
                odd += 1

        print(f"Even: {even} and Odd: {odd}")

C = CountEvenOdd()
C.getAll(50)