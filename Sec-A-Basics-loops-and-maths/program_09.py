## Check if a number is Palindrome

class Palindrome:
    def __init__(self, num : int):
        self.num = num

    def isPalindrome(self)->bool:
        """
        this function finds the
        given number is palindrome
        or not
        """
        sum = 0
        temp = self.num

        while temp > 0:
            rem = temp % 10
            sum = sum * 10 + rem
            temp //= 10

        return sum == self.num


P = Palindrome(12321)
print(P.isPalindrome())