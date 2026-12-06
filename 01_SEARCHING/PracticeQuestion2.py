#Find 100 in the given list.

arr = [10,20,30,40,50,60,70]
search = 100
found = False

for i in range(len(arr)):
    if arr[i] == search:
        print("Element found at index: ",i)
        found = True
        break
if found == False:
    print("element not found")