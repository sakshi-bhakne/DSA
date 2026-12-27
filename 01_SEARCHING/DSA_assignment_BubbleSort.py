# Q3.Write a program to accept array elements from user and perform following operations 
#           a. Create Bubble_Sort Function to sort given array 
#           b. Create Binary_Search  Function to search any elements in the data set


def Bubble_Sort(num):
    for i in range(len(num)):
        for j in range(len(num)-i-1):#compare two adjecent elements
            if num[j] > num[j+1]:#checks num greater than next number
                num[j],num[j+1] = num[j+1],num[j]#exchnage the position

def Binary_Search(num,target):
    low = 0
    high = len(num)-1

    while low <= high:
        mid = (low+high)//2
        if num[mid] == target:
            return mid
        elif num[mid] < target:
            low = mid+1
        else:
            high = mid-1
    return -1

num = []
n = int(input("Enter number of elements: "))

for i in range(n):
    a = int(input("Enter element: "))
    num.append(a)
Bubble_Sort(num)

print("Sorted Array:",num)

target = int(input("Enter element to search: "))
print("Position:",Binary_Search(num,target))