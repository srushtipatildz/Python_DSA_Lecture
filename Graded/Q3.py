def Bubble_Sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

    return arr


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

# Bubble Sort
Bubble_Sort(arr)

print("Sorted array:", arr)

# Binary Search
key = int(input("Enter element to search: "))

result = Binary_Search(arr, key)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")