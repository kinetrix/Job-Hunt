def quick_sort(arr, low, high):
    if low < high:
        p = partition(arr, low, high)
        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)


def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


''' Pseudocode:
QuickSort(A, low, high):
    if low < high:
        p = Partition(A, low, high)
        QuickSort(A, low, p - 1)
        QuickSort(A, p + 1, high)


Partition(A, low, high):
    pivot = A[high]
    i = low - 1

    for j from low to high - 1:
        if A[j] <= pivot:
            i = i + 1
            swap A[i] and A[j]

    swap A[i + 1] and A[high]
    return i + 1
Time Complexity: O(n log n) in average and best cases, O(n^2) in worst case
'''