# arranging either in ascending or decsending order by comparing adjcent 
# elements and swapping them if they are in the wrong order!
def bubble_sort(arr):
    n=len(arr)

    for i in range(n): #for passes
        for j in range(0,n-i-1): # for swapping
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
array=[3,5,4,9,8,1]
result=bubble_sort(array)
print("sorted array:",result)

