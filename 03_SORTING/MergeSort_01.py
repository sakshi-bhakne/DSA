def merge_sort(arr):#creates a function.
    if len(arr) <=1:
        return arr
    mid = len(arr)//2 #this finds the middle position of list.
    left = arr[:mid]
    right = arr[mid:]
    merge_sort(left)
    merge_sort(right)
    i=0
    j=0
    k=0
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            arr[k] = left[i]
            i = i+1
        else:
            arr[k] = right[j]
            j = j+1
        k = k+1
    while i < len(left):
        arr[k] = left[i]
        i += 1
        k += 1
    while j < len(right):
        arr[k] = right[j]
        j+=1
        k+=1
arr = [28,17,44,4,10,11,80]
merge_sort(arr)
print("sorted array: ",arr)

    