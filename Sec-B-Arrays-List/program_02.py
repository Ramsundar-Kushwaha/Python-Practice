## Sum of all elements of a list

def get_sum(list:list)->int:
    sum = 0
    for num in list:
        sum += num
    return sum

print(get_sum([2, 4, 1, 8]))