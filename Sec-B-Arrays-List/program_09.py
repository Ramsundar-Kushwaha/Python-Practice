## Count frequency of each element

def count_frequency(list:list)->None:
    max_el = max(list)
    freq = [0] * (max_el + 1)

    for i in list:
        freq[i] += 1

    seen = set()
    for i in list:
        if i not in seen:
            seen.add(i)
            print(f"{i} : {freq[i]}")

count_frequency([1, 1, 2, 1, 1, 2, 3, 4, 6, 6, 9, 0, 4])