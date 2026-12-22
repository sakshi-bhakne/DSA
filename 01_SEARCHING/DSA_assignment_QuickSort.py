# 2. Write a program to accept array elements from user and write a quick sort function to sort the array elements
def quick_sort(arr):
    if len(arr)<=1:
        return arr
    pivot = arr[0]#element select for comparing

    left = []
    right = []

    for i in arr[1:]:
        if i < pivot:
            left.append(i)
        else:
            right.append(i)
    return quick_sort(left) + [pivot] + quick_sort(right)
arr = []

n = int(input("enter number of elements: "))

for i in range(n):
    num = int(input("enter element: "))
    arr.append(num)

print("original Array: ",arr)
result = quick_sort(arr)
print("Sorted array: ",result)







