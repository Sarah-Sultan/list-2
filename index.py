# 1 create a list of 5 num and uses a for loop to print each number
from gettext import find
from matplotlib.pylab import positive
from numpy import average


numbers = [1,2,3,4,5,6]
for i in numbers:
     print(i)

# 2 create a program to find sum of all elementin a list using a loop
numbers = [10,20,30]
total = 0
for n in numbers:
    total = total + n

print(total)

# 3 give a list of numbers print only the even using loop
num = [1,2,3,4,5,6,8]
for i in num:
     if i % 2 == 0:
          print(i)

 # 4 create a list of name and print each name using for loop  
name= ["sarah", "bushra", "sidra"] 
for i in name:
     print(i)      

# 5 write a program to count how many elements are there in list using a loop
list = [1,2,3,4,5,6]
count = 0
for i in list:
     count = count + 1
print(count) 

# 6 using a whie loop to print all element of a list 
numbers = [10, 20, 30]
i = 0
while i < len(numbers):
     print(numbers[i])
     i = i + 1

# 7 Given a list of numbers, find the largest number using a loop.
numbers = [5, 20, 10, 50]
largest = numbers[0]
if n in numbers:
     if n > largest:
          largest = n
print(largest)

# 8 Write a program to print the reverse of a list using a loop.
numbers = [1, 2, 3, 4]
for i in range(len(numbers)-1, -1, -1):
     print(numbers[i])

#  9. Create a list of numbers and print the square of each number using a loop. 
numbers = [2, 3, 4]
for n in numbers:
     print(n*n)

# 10 Given a list of marks, calculate the average marks using a loop.    
marks = [60, 70, 80]
total = 0
for m in marks:
     total = total + m

average = total / len(marks)
print(average)     

# 11 Write a program to check whether a specific number exists in a list or not.
numbers = [1, 2, 3, 4]
find = 3

if find in numbers:
     print("number exists")
else:
     print("not found")    

# 12 Create an empty list and add 5 numbers to it using a loop.  
numbers = []

for i in range(5):
     num = int(input("enter number: "))
     numbers.append(num)
print(numbers)

# 13 Given a list of numbers, count how many numbers are greater than 10.
numbers = [5, 12, 20, 7]
count = 0

for n in numbers:
     if n > 10:
          count = count + 1

# 14 Write a program to print list elements with their index number. 
names = ["Ali, Sarah, Ahmed"]
for i in range(len(names)):
     print(i, names[i])

# 15 Given a list of integers, create a new list that contains only positive numbers.
numbers = [-5, 10, -2, 8]
positive = []
for n in numbers:
     if n > 0:
          positive.append(n)

print(positive)               
     