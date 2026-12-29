def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0,n-i-1):
            if arr[j] < arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]#swapped positions
    return arr
def binary_search(arr,target):
    low = 0
    high = len(arr) -1
    while low<=high:
        mid = (low+high)//2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid +1
        else:
            high = mid-1
    return -1

n = int(input("enter the no. of elements: "))
arr=[]

for i in range(n):
    num = int(input("enter the element: "))
    arr.append(num)
print("Desending order: ",bubble_sort(arr))

target=int(input("enter no. to search: "))
print("binary search: ",binary_search(arr,target))