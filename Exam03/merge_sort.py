# def merge_sort(arr):
#     if len(arr)<=1:
#         return arr
#     mid=len(arr)//2
#     left=arr[:mid]
#     right=arr[mid:]
#     left=merge_sort(left)
#     rigt=merge_sort(right)
#     return merge(left,right)
# def merge(left,right):
#     result=[]
#     i=0
#     j=0

#     while i<len(left) and j<len(right):
#         if left[i]<right[j]:
#             result.append(left[i])
#             i=i+1
#         else:
#             result.append(right[j])
#             j=j+1
#     result.extend(left[i:])
#     result.extend(right[j:])
#     return result
# array=[34,56,78,90]
# print(merge_sort(array)) 


# one more:
def merge_sort(arr):
    n=len(arr)
    if n<=1:
        return arr
    mid=n//2
    left=arr[:mid]
    right=arr[mid:]
    left=merge_sort(left)
    right=merge_sort(right)
    return merge(left,right)
def merge(left,right):
    i=0
    j=0
    result=[]
    while i<len(left)and j<len(right):
        if left[i]<right[j]:
            result.append(left[i])
            i=i+1
        else:
            result.append(right[j])
            j=j+1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
array=[12,34,45,66,77,93,44,56,87,90]
print(merge_sort(array))