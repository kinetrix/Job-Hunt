def bubble_sort(arr):
    n = len(arr)

    while True:
        swapped = False

        # Compare adjacent pairs
        for i in range(n - 1):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]  # Swap
                swapped = True

        # If no swaps happened, array is sorted
        if not swapped:
            break

    return arr



''' Pseudocode:
BubbleSort(A):
    n = length(A)

    repeat
        swapped = false

        for i from 0 to n-2:
            if A[i] > A[i+1]:
                swap A[i] and A[i+1]
                swapped = true

    until swapped == false

    return A
Time Complexity: O(n) in best case (already sorted), O(n^2) in average and worst cases
'''