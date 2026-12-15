def binarySearch(arr, key):

    start = 0
    end = len(arr) - 1

    while start <= end:

        mid = (start + end) // 2

        if arr[mid] == key:
            return mid

        elif arr[mid] < key:
            start = mid + 1

        else:
            end = mid - 1

    return -1


arr = [10, 20, 30, 40, 50, 60, 70]
key = 40

result = binarySearch(arr, key)

