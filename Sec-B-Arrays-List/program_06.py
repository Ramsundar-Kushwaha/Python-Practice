## Second largest element in the list

def get_second_largest(list:list)->int:
    list.sort()
    right = len(list) - 1
    first_largetst = list[right]
    second_largest = None

    while right >= 0:
        if list[right] == first_largetst:
            right -= 1
        else:
            second_largest = list[right]
            break
    return second_largest

print(get_second_largest([1, 2, 0, 99, 27, 27.001, 5, 2, 0]))