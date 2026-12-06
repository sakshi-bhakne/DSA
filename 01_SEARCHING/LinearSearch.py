#Linear search

arr = [10,20,30,40,50] #create a list
search = int(input("enter a number to search: ")) # Take elememt from the user
found = False # For now assume elemnt not found

for i in range(len(arr)):# check every elemt in list one by one
    if arr[i] == search:#compare the current element with the search element.
        print("Element found at index: ",i)
        found = True
        break
if found == False:#if element is not found display message
    print("Element not found")