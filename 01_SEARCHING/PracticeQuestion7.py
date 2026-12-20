# Question 1: Search an element and print its position

arr = [5,10,15,20,25]
target = 20

for i in range(len(arr)):
    if arr[i] == target:
        print("position: ",i+1)
        break
else:
    print("not found")

# solved  using function:
def count_occurance(arr,target):
    count = 0
    for i in range(len(arr)):
        if arr[i] == target:
            count = count + 1
            return count
arr = [10,20,30,40]
target = 30
result = count_occurance(arr,target)
print("count: ",result)