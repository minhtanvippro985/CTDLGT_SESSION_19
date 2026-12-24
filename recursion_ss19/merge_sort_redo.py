def merge(left , right):
    result = []
    i = j = 0 
    
    while i < len(left) and j < len(right):
        if left[i] > right[j]:
            result.append(right[j])
            j += 1
        else:
            result.append(left[i])
            i += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(list_array):
    if len(list_array) <= 1:
        return list_array[:]

    mid = len(list_array) // 2
    left = merge_sort(list_array[:mid])
    right = merge_sort(list_array[mid:])
    return merge(left , right)


array = [6 , 7 , 4 , 9 , 5 , 3  , 3 , 6]

print(merge_sort(array))