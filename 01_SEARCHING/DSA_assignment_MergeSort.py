# 1. Sort the following data using merge sort algorithm [28, 17, 44, 5, 10, 81, 11]

def merge_sort(arr):
    if len(arr) > 1:#it checks whetehr the array has more than one ele.
        mid = len(arr)//2#finds the mid
        left = arr[:mid]#takes element from start to index 2
        right = arr[mid:]#takes element from mid to end

        merge_sort(left)#further divides the array into smaller array
        merge_sort(right)

        i = 0
        j = 0
        k = 0

        while i < len(left) and j < len(right):#compares the both array 
            if left[i]<right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1

        while i < len(left):#if the left array has remaining element than it will copied to original aaray.
            arr[k] = left[i]
            i+=1
            k+=1
        while j < len(right):
            arr[k]=right[j]
            j+=1
            k+=1
arr = [28, 17, 44, 5, 10, 81, 11]

merge_sort(arr)

print("Sorted Array:",arr)




