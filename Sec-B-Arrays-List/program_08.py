## Remove duplicates while preserving order

def remove_duplicate(list:list)->list:
    seen = set()
    ans = []
    for i in list:
        if i not in seen:
            seen.add(i)
            ans.append(i)
    return ans


l1 = [1, 2, 0, 1, 2, 2, 1, 9, 0, -1]
print(remove_duplicate(l1))