def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

    # Merge the two sorted halves
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Add remaining elements
    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    return result



''' Pseudocode:
MergeSort(A):
    if length(A) <= 1:
        return A

    mid = length(A) // 2

    left = MergeSort(A[0 : mid])
    right = MergeSort(A[mid : end])

    return Merge(left, right)


Merge(left, right):
    result = empty list
    i = 0
    j = 0

    while i < length(left) and j < length(right):
        if left[i] <= right[j]:
            append left[i] to result
            i = i + 1
        else:
            append right[j] to result
            j = j + 1

    while i < length(left):
        append left[i] to result
        i = i + 1

    while j < length(right):
        append right[j] to result
        j = j + 1

    return result
Time Complexity: O(n log n) in all cases (best, average, worst)
'''