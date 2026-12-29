def merge_sort(arr):
    if len(arr)<=1:
        return arr
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    left = merge_sort(left)
    right=merge_sort(right)

    i=0
    j=0
    k=0
    while i<len(left) and j<len(right):
        if left[i] >right[j]:
            arr[k] = left[i]
            i+=1
        else:
            arr[k]=right[j]
            j+=1
        k+=1
    while i <len(left):
        arr[k]=left[i]
        i+=1
        k+=1
    while j <len(right):
        arr[k]=right[j]
        j+=1
        k+=1
    return arr

n=int(input("enter the no. elements: "))

arr=[]
for i in range(n):
    num=int(input("enter the element: "))
    arr.append(num)
print("merge sort: ",merge_sort(arr))
