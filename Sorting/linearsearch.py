#on both sorted and unsorted arrays.
key=3
def linearSearch(array):
    for i in range(0,len(array)):
        if array[i]==key:
            return i
arr=[2,3,4,5,6]
res=linearSearch(arr)
print(res)