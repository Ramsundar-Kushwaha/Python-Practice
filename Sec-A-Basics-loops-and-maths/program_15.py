## Print all prime numbers between 1 and N

class Prime:
    def isPrime(self, num:int)->bool:
        if num <= 1:
            return False
        
        for i in range(2, (num//2) + 1):
            if num % i == 0:
                return False

        return True
    
    def printPrime(self, num:int)->None:
        for i in range(1, num + 1):
            if self.isPrime(i):
                print(i, end=" ")

P = Prime()
P.printPrime(100)

    