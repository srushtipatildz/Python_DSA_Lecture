# def quick_sort(arr):
#     n=len(arr)
#     if n<=1:
#         return arr
#     pivot=arr[0]
#     left=[]()
#     right=[]
#     for i in range(1,n):
#         if arr[i]<pivot:
#             left.append(arr[i])
#         else:
#             right.append(arr[i])
#     return quick_sort(left)+[pivot]+quick_sort(right) 
# array=[12,34,45,66,78,90]
# print(quick_sort(array))


def quick_sort(arr):
    n=len(arr)
    if n<=1:
        return arr
    pivot=arr[0]
    left=[]
    right=[]
    for i in range(1,n):
        if arr[i]<pivot:
            left.append(arr[i])
        else:
            right.append(arr[i])
    return quick_sort(left)+[pivot]+quick_sort(right)
array=[12,34,56,67,90]
print(quick_sort(array))