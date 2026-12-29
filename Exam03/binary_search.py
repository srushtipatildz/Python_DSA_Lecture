def binary_search(arr,key):
    n=len(arr)
    start=0
    end=n
    while start<=end:
        mid=(start+end)//2
        if arr[mid]==key:
            return mid 
        elif arr[mid]<key:
            start=mid+1
        else:
            end=mid-1
    return -1
array=[12,34,56,79,100]
print(binary_search(array,100))

        
