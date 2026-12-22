##Q-1
# list=[1,2,3,4,5,6,7,8]
# print(list[0])
# print(list[-1])
##Q-2
# numbers = [12, 7, 19, 4, 10]
# numbers[1]=70
# numbers.append(25)
# numbers.insert(2,99)
# print(numbers)
##Q-3
# values = [5, 10, 15, 20, 25, 30]
# newlist=[5,10,15,20]
# print(values)
# print(newlist)
##Q-4
# numbers=[1,2,3,4,5,6,7,8,9,10]
# numbers.reverse()
# print(numbers[0::2])
##Q-5
# items = [3, 6, 3, 9, 3, 12]
# print(items.count(3))
# items.remove(3)
# print(items)
##Q-6
# numbers = [14, 3, 8, 21, 6, 11, 18, 5]
# num1=numbers[0:4]
# num2=numbers[4:9]
# print(numbers)
# print(num1,num2)
##Q-7
# marks = [45, 82, 67, 90, 58, 76]
# total=marks[0]+marks[1]+marks[2]+marks[3]+marks[4]+marks[5]
# avg=total/6
# print(f"total marks:",total,"avg marks:",avg)
##Q-8
# data = [10, 20, 30, 40, 50, 60, 70]
# num=data[1:6]
# num.reverse()
# print(data)
# print(num)
##Q-9
# matrix=[
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# for i in matrix:
#     print(sum(i))
#Q-10
# matrix = [
#  [2, 4, 6], 
#  [1, 3, 5],
#  [7, 8, 9]
# ]
# for i in range(len(matrix)):
#     count=0
#     for j in range(len(matrix[0])):
#         count+=matrix[j][i]
#         print(matrix[j][i],end=" ")
#     print(count)  
# #Q11
# ###TUple problem solving
# #Q-1
# tuple=(1,2,3,4,5)
# print(len(tuple))
# #Q-2
# fruit=("apple","banana","mango","kivi","grapes","orange")
# print("first:",fruit[0])
# print("third:",fruit[2])
# print("last:",fruit[-1])
# #Q-3
# word=("python","is","fun")
# print(type(word))
# #Q-4
# numbers = (10, 20, 30, 40, 50)
# print("30 exists:",30 in numbers)
# print("60 exists:",60 in numbers)
# #Q-5
# numbers = (10, 20, 10, 30, 10, 40, 20)
# print("10 appears:",numbers.count(10))
# print("20 appears:",numbers.count(20))
# #Q-6
# marks = (75, 85, 90, 65, 95)
# print("Minimum:",min(marks))
# print("Maximum",max(marks))
# print("Total:",sum(marks))
# print("Average:",(sum(marks))/5)
# #Q-7
# numbers = (10, 20, 30, 40, 50, 60, 70, 80)
# print(numbers[2:6])
# print(numbers[0:4])
# print(numbers[5:8])
# print(numbers[::-1])
# #Q-8
# a=(1,2,3)
# b=(4,5,6)
# print(a+b)
# print(a*3)
# print(len(a+b))
# #Q-9
# students = ("Rahul", 21, 85, "Python")
# Name,Age,Marks,Subject=students
# print(Name)
# print(Age)
# print(Marks)
# print(Subject)
# #Q-10
# numbers = (10, 15, 20, 25, 30, 35, 40, 45)
# even=()
# odd=()
# for num in numbers:
#     if num%2==0:
#         even+=(num,)
#     else:
#         odd+=(num,)  
# print("Even:",even) 
# print("odd:",odd)       
# #Q-11
# numbers = (10, 50, 30, 80, 60, 80, 40)
# print("largst:",max(numbers))
# for number in numbers:
#     if 50<number<max(numbers):
#         print("second largest:",number)
# #Q-12
# numbers = (10, 20, 10, 30, 20, 40, 30, 50)
# updated = ()
# for num in numbers:
#     if num not in updated:
#         updated += (num,)
# print("Original:", numbers)
# print("Updated:", updated)
# #Q-13
# numbers = (10, 20, 10, 30, 20, 10, 40, 30)
# frequency = {}
# for num in numbers:
#     if num in frequency:
#         frequency[num] += 1
#     else:
#         frequency[num] = 1
# for num, count in frequency.items():
#     print(num, ":", count)
# print("10:",numbers.count(10))
# print("20:",numbers.count(20))
# print("30:",numbers.count(30))
# print("40:",numbers.count(40))
# #Q-14
# numbers = (10, -5, 0, 20, -15, 30, 0, -10)
# positive=()
# negative=()
# Zero=()
# for nums in numbers:
#     if nums>0:
#         positive+=(nums,)
#     elif nums<0:
#         negative+=(nums,)
#     else:
#         Zero+=(nums,) 
# print("positive:",positive) 
# print("negative:",negative) 
# print("Zero:",Zero)  
# #Q-15
# students = (("Rahul", 85), ("Priya", 92), ("Amit", 67),
#             ("Neha", 95), ("Raj", 74))
# total = 0
# count = 0
# topper = ""
# highest = 0
# for name, marks in students:
#     print(name, ":", marks)
#     total += marks
#     if marks > highest:
#         highest = marks
#         topper = name
#     if marks >= 80:
#         count += 1
# average = total / len(students)
# print("Topper:", topper)
# print("Highest Marks:", highest)
# print("Total Marks:", total)
# print("Average Marks:", average)
# print("Students scored 80 or above:", count)
####set Problem solving#######
# #Q-1
# set={10,20,30,40,50}
# print(set)
# #Q-2
# numbers = [5, 10, 5, 15, 10, 20]
# value=set(numbers)
# print(value)
# #Q-3
# fruits = {'apple', 'banana'}
# fruits.add("mango")
# print(fruits)
# #Q-4
# colors = {'red', 'blue'}
# colors.update(["green","yellow"])
# print(colors)
# #Q-5
# allowed = {'read', 'write', 'share'}
# print("write" in allowed)
# print("delete" in allowed)
# #Q-6
# numbers = {10, 20, 30, 40}
# numbers.remove(20)
# numbers.discard(50)
# print(numbers)
# #Q-7
# A = {1, 2, 3, 4} 
# B = {3, 4, 5, 6}
# print(A|B)
# #Q-8
# A = {10, 20, 30, 40}
# B = {30, 40, 50, 60}
# print(A&B)
# #Q-9
# A = {1, 2, 3, 4, 5}
# B = {3, 4, 5, 6}
# print(A-B)
# print(B-A)
# #Q-10
# word = 'programming'
# new=set(word)
# print(len(new))
# #Q-11
# A = {2, 4, 6, 8, 10}
# B = {6, 8, 10, 12, 14}
# print(A|B)
# print(A&B)
# print(A-B)
# print(B-A)
# #Q-12
# python_students = {101, 102, 103, 104, 105}
# java_students = {104, 105, 106, 107}
# print(python_students|java_students)
# print(python_students-java_students)
# print(java_students-python_students)
# print(python_students&java_students)
# #Q-13
# math = {'Asha', 'Ravi', 'Neha', 'Jay'}
# science = {'Neha', 'Jay', 'Mira', 'Ravi'}
# c=math|science
# print(len(c))
# #Q-14
# sentence = 'python is easy and python is powerful'
# word=sentence.split()
# word.remove("python")
# value=set(word)
# print(value)
# print(len(value))
# #Q-15
# available = {'pen', 'book', 'pencil', 'eraser', 'scale'}
# requested = {'book', 'pen','marker', 'scale', 'folder'}
# print(available|requested)
# print(available&requested)
# print(len(available|requested))
