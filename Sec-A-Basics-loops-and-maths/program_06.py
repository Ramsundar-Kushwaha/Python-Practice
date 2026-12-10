## Check if a number is prime

class Prime:
    def __init__(self, num: int):
        self.num = num

    def isPrime(self)->bool:
        if self.num < 2:
            return False
        
        n = self.num // 2
        for i in range(3, n):
            if self.num % i == 0:
                return False

        return True

P = Prime(7)
print(P.isPrime())