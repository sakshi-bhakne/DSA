#Find 50 in given list:

arr = [10,20,30,40,50,60]
found = False
search = 50

for i in range(len(arr)):
    if arr[i] == search:
        print("Element found at index: ",i)
        found = True
        break
if found == False:
    print("Element not found")