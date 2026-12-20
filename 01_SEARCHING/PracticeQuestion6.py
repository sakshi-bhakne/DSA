#Linear search using function:

def linear_search(arr,key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1
arr = [10,20,30,40,50,60,70,80]

result = linear_search(arr,30)
print(result)