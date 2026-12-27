def binary_search(arr,key):
    n=len(arr)
    start=0
    end=n-1
    while start<=end:
        mid=(start+end)//2   
        if arr[mid]==key:
            return mid
        elif arr[mid]<key:
            start=mid+1 
        else:
            end=mid-1
    return -1
array=[1,4,5,7,10,20]

print(binary_search(array,10))

