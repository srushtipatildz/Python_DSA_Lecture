def Binary_Search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    return -1

# Accept array elements
n = int(input("Enter size of array: "))

arr = []

print("Enter array elements:")
for i in range(n):
    num = int(input())
    arr.append(num)


# Binary Search
key = int(input("Enter element to search: "))

result = Binary_Search(arr, key)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")