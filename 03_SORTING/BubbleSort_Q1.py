arr=[2,4,5,7,1]
n = len(arr)
for i in range(n):
    for j in range(0,n-i-1):#compare adjecent elements.
        if arr[j] > arr[j+1]:
            arr[j],arr[j+1] = arr[j+1],arr[j]
print("sorted array: ",arr)
