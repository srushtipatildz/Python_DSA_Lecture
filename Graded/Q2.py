# Quick sort
def partition(arr, low, high):
    if low >= high:
        return

    pivot = arr[low]
    i = low + 1
    j = high

    while i <= j:
        while i <= j and arr[i] <= pivot:
            i = i + 1

        while i <= j and arr[j] > pivot:
            j = j - 1

        if i <= j:
            arr[i], arr[j] = arr[j], arr[i]

    arr[low], arr[j] = arr[j], arr[low]

    partition(arr, low, j - 1)
    partition(arr, j + 1, high)


# Accept array elements from user
n = int(input("Enter size of array: "))

arr = []

print("Enter array elements:")
for i in range(n):
    num = int(input())
    arr.append(num)

# Apply Quick Sort
partition(arr, 0, len(arr) - 1)

print("Sorted array:", arr)
