def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        min_index = i

        # Find the index of the smallest element in the remaining array
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        # Swap the found minimum element with the first element
        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr



''' Pseudocode: 
SelectionSort(A):
    n = length(A)

    for i from 0 to n-1:
        min_index = i

        for j from i+1 to n-1:
            if A[j] < A[min_index]:
                min_index = j

        swap A[i] and A[min_index]

    return A
Time Complexity: O(n^2) in all cases (best, average, worst)
'''