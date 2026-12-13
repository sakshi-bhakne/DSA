# Search 40 and print its position instead of its index.
arr = [10,20,80,40,90]
search = 80

for i in range (len(arr)):
    if arr[i] == search:
        print("element found at position: ",i+1)
        break
else:
    print("element not found")