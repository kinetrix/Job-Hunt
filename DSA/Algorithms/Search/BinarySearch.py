def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


'''
Pseudocode:
BinarySearch(A, target):
    low = 0
    high = length(A) - 1

    while low <= high:
        mid = (low + high) // 2

        if A[mid] == target:
            return mid
        else if A[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1   // target not found
Time Complexity: O(log n)
Space Complexity: O(1)
'''


# Recursive version
def binary_search_recursive(arr, low, high, target):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, mid + 1, high, target)
    else:
        return binary_search_recursive(arr, low, mid - 1, target)
    

'''
Pseudocode:
BinarySearch(A, low, high, target):
    if low > high:
        return -1

    mid = (low + high) // 2

    if A[mid] == target:
        return mid
    else if A[mid] < target:
        return BinarySearch(A, mid + 1, high, target)
    else:
        return BinarySearch(A, low, mid - 1, target)
Time Complexity: O(log n)
Space Complexity: O(log n) due to recursion stack
'''