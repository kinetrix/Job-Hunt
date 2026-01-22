def insertion_sort(arr):
    n = len(arr)

    for i in range(1, n):
        key = arr[i]
        j = i - 1

        # Shift larger elements to the right
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        # Insert the key into the correct position
        arr[j + 1] = key

    return arr


''' Pseudocode:
InsertionSort(A):
    n = length(A)

    for i from 1 to n-1:
        key = A[i]
        j = i - 1

        while j >= 0 and A[j] > key:
            A[j + 1] = A[j]
            j = j - 1

        A[j + 1] = key

    return A
Time Complexity: O(n) in best case (already sorted), O(n^2) in average and worst cases
'''