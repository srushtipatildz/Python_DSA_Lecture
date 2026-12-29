# def bubble_sort(arr):
#     n=len(arr)
#     passes=0
#     comparisons=0
#     for i in range(n):
#         passes+=1
#         for j in range(n-i-1):
#             comparisons=comparisons+1
#             if arr[j]<arr[j+1]:
#                 arr[j],arr[j+1]=arr[j+1],arr[j]
#     print("Passes:",passes)
#     print("Comparisons:",comparisons)
#     return arr 
# array=[93,56,77,89,344,54,23]
# print(bubble_sort(array)) 

def bubble_sort(arr):
    n=len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
array=[12,34,45,67,89,30]
print((bubble_sort(array)))