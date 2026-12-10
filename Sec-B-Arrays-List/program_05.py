## Check if a list is sorted in ascending order

def isSorted(list:list, order='ASEC'):
    if order.upper() == 'ASEC':
        for i in range(1, len(list)):
            if list[i - 1] > list[i]:
                return False
    elif order.upper() == 'DESC':
        for i in range(1, len(list)):
            if list[i - 1] < list[i]:
                return False
    else:
        print("Invalid Order")
        return False
    return True

print(isSorted([1, 2, 3,  4, 4], order='asec'))