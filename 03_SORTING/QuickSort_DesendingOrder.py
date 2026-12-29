def QuickSort(arr):
    if len(arr)<=1:
        return arr
    pivot=arr[0]
    left=[]
    right=[]
    for i in arr[1:]:
        if i > pivot:
            left.append(i)
        else:
            right.append(i)
    return QuickSort(left)+[pivot]+QuickSort(right)
n=int(input("enter the no. of elements: "))
arr=[]
for i in range(n):
    num=int(input("enter the element: "))
    arr.append(num)
print("Desending order:  ",QuickSort(arr))

            