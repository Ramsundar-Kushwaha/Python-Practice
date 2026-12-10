## Remove duplicates from a list

def remove_duplicate(list:list)->list:

    list.sort()
    k = 1
    for i in range(1, len(list)):
        if list[i - 1] != list[i]:
            list[k] = list[i]
            k += 1

    return list[:k]

print(remove_duplicate([1, 3, 9, 0, 3, 3, 9, 1, 2]))