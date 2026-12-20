# Question 2: Count how many times an element occurs
arr = [10, 20, 10, 30, 10, 40]
target = 10

count = 0

for i in range(len(arr)):
    if arr[i] == target:
        count = count + 1
print("count: ",count)