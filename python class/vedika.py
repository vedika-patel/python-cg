# import copy

# original = [[1, 2], [3, 4]]
# deep_copied_list = copy.deepcopy(original)  # Deep copy

# deep_copied_list[0][0] = 99

# print(original)         # Output: [[1, 2], [3, 4]] (Original bilkul safe hai!)
# print(deep_copied_list) # Output: [[99, 2], [3, 4]]# Output: [[99, 2], [3, 4]]
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# for row in matrix:
# #     for col in row:
# #         print(col, end=" ")
# #     print()
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# # total = 0
# # for row in matrix:
# #     for col in row:
# #         print(col, end=" ")
# #         total += col
# #     print()
# # print("Sum of all elements:", total)
# # total=0
# # for i in range(len(matrix)):
# #     for j in range(len(matrix[i])):
# #         print(matrix[j][i], end=" ")
# row=int(input("enter the row:"))
# col=int(input("enter the colum:"))
# matrix=[]
# for i in range(row):
#     list=[]
#     for j in range(col):
#         element=int(input(f"enter the elements,{i,j}:"))
#         sum=0
#         list.append(element)
#     matrix.append(list)
# for i in range(row):
#     for j in range(col):
#         print(matrix[i][j],end=" ")
#     print()    
# num={1,2,3,4,5}
# num.add(10)
# num.add(50)
# print(num)
# if 5 in num:
#   num.remove(3)
# num.discard(10)
# print(num)
# print("10" in num)
# result=num.clear()
# print(result)
# numbers = {10, 20, 30}
# numbers.remove(20)
# numbers.discard(99)  # No error, even though 99 is missing
# print(numbers)       # {10, 30} (order may vary)
# first={}
# print(first)
# first=dict()
# print(first)
# person=dict(name="vedika",age=19,city="HMT")
# print(person["city"])
# print(person.get("name","addthe name"))
# print(person.get("gread"))
# print(person.get("rollnumber","key error"))
# student = {"name": "Mina", "age": 21, "city": "Pune"}
# student.update({"age": 23, "course":["python",{"marks":92}]})
# print(student["course"][1]["marks"])
# student = {"name": "Mina", "age": 21, "city": "Pune"}
# student.pop("city")
# print(student)
# print(student.popitem())
# print(student)
# student.clear()
# # print(student)
# student = {"name": "Mina", "age": 21, "city": "Pune"}
# for value in student:
#     print(value)
# for value in student.values():
#     print(value)    
# for key,value in student.items():
#     print(key,value)
# def prime(start,end):
#     for num in range(end+1):
#         if num>1:
#             for num in range(end+1):
#                 print(num)
# prim"e(1,100)  
# def prime(start, end):
#     for num in range(start, end + 1):
#         if num > 1:
#             for i in range(2, num):
#                 if num % i == 0:
#                     break
#             else:
#                 print(num)
# prime(1, 100)
# try:
#     num=int(input("enter the num:"))
#     num1=int(input("enter the num1:"))
#     c=num/num1
# except ValueError as error:
#     print("Error:",error)
# except ZeroDivisionError as error:
#     print("Error:",error) 
# else:
#     print("Result:",c)       
# finally:
#     print("program finished!")
# try:
#     with open("students.txt", "r", encoding="utf-8") as file:
#         print(file.read())
# except FileNotFoundError:
#     print("Student file not found")
# set4=len(set2)


