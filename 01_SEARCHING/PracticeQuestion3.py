#Count how many times 20 appears in the list.

arr = [20,30,20,10,50,80,70]
count = 0

for i in range(len(arr)):
    if arr[i] == 20:
        count = count + 1
if count > 0:
    print("20 appears",count,"times")
else:
    print("element not in list.")