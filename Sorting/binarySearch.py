def binarySearch(arr,key):
    n=len(arr)
    start=0
    end=n-1
    
    while start<=end:
        mid=(start+end)//2
        if arr[mid]==key:
            return arr[mid]
        elif arr[mid]<key:
            start=mid+1
        else:
            end=mid-1
    return -1


array=[20,34,56,76,89,90]
key=34
res=binarySearch(array,key)
print(res)