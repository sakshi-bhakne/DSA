def quick_sort(arr):

    if len(arr) <= 1:
        return arr

    pivot = arr[0]
    left = []
    right = []

    for i in arr[1:]:
        if i < pivot:
            left.append(i)
        else:
            right.append(i)

    return quick_sort(left) + [pivot] + quick_sort(right)


def binary_search(arr, target):

    low = 0
    high = len(arr) - 1

    while low <= high:

        mid = (low + high) // 2

        if arr[mid] == target:
            return mid

        elif arr[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return -1


arr = [25, 10, 40, 5, 30, 15]

sorted_arr = quick_sort(arr)

print("Sorted array:", sorted_arr)

target = int(input("Enter element to search: "))

result = binary_search(sorted_arr, target)

if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")