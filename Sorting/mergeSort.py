# Divide and conquer
# keep dividing the array into smaller parts and keep dividing 
#   until each part has only one element 
def merge_sort(arr):
    if len(arr)<=1:
        return arr
    mid=len(arr)//2 
    left=arr[:mid]
    right=arr[mid:]
    left=merge_sort(left)
    right=merge_sort(right)

    return merge(left,right)

def merge(left,right):
    result=[]
    i=0 
    j=0 

    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            result.append(left[i])
            i=i+1
        else:
            result.append(right[j])
            j=j+1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

array = [38, 12, 27, 43, 9, 31, 18, 25]
print("Merge Sorted:",merge_sort(array))