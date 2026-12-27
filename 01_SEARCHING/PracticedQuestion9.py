# Question: Student Roll Number Searching

def search_student(arr,target):
    low = 0 
    high = len(arr) - 1
    while low <= high:
        mid = (low+high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
arr = [10,11,12,13,14,15,16,17,18,19,20]
target = 16

result = search_student(arr,target)
if  result != -1:
    print("element found at index: ",(result))
else:
    print("element not found") 