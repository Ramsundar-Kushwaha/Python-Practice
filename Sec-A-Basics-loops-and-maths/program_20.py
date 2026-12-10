## Check if a number is perfect number

class PerfectNumber:
    def is_perfect(self, num:int)->bool:
        sum = 0
        for i in range(1, num//2 + 1):
            if num % i == 0:
                sum += i

        return sum == num


P = PerfectNumber()
print(P.is_perfect(6))