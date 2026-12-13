# Accept a number from the user and search it in an array.

arr = [2,5,7,9,4,6]
search = int(input("enter number to search: "))
found = False

for i in range(len(arr)):
    if arr[i] == search:
        print("element found at index: ",i)
        found = True
        break
if found == False:
    print("element not found")