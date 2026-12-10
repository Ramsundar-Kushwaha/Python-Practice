## Reverse a list

def reverse_list(list:list, inplace=False)->list:
    if inplace:
        left = 0
        right = len(list) - 1
        while left < right:
            temp = list[left]
            list[left] = list[right]
            list[right] = temp
            left += 1
            right -= 1
        return list

    return list[::-1]

l1 = [1, 2, 3, 4, 5]
l2 = reverse_list(l1, inplace=True)
print(l1)
print(l2)
print(l1 is l2)