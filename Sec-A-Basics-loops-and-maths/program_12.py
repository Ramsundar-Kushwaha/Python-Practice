## Check if a number is armstrong or not

class ArmStrong:
    def __init__(self, num : int):
        self.num = num

    def __get_digit(self, num : int)->int:
        return num % 10

    def __gt_digit_count(self, num : int)->int:
        if num == 0:
            return 1
        
        count = 0
        while num > 0:
            self.__get_digit(num)
            count += 1
            num //= 10

        return count

    def isArmstrong(self)->bool:

        num = self.num

        x = self.__gt_digit_count(num)

        sum = 0

        while num > 0:
            sum += self.__get_digit(num)**x
            num //= 10

        return sum == self.num
A = ArmStrong(153)
print(A.isArmstrong())