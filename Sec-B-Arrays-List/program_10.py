## Move zeros to end preserving order

def move_zeros_to_end(List:list)->None:
    ## 7 0 0 1 2 0 3 0 5

    k = 0
    for i in range(len(List)):
        if List[i] != 0:
            temp = List[k]
            List[k] = List[i]
            List[i] = temp
            k += 1

List = [7, 0, 0, 1, 2, 0, 3, 0, 5]
move_zeros_to_end(List)
print(List)