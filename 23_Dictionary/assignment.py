# #Q-1
# student = {"name": "Mina", "age": 21,}
# print(student)
# #Q-2
# info={'name': 'Ravi', 'city': 'Pune'}
# print(info["city"])
# #Q-3
# info={'item': 'pen', 'price': 10}
# info["price"] = 15
# print(info)
# #Q-4
# info={'name': 'Mina'}
# info["course"]= "Python"
# print(info)
# #Q-5
# color={'red': '#f00', 'green': '#0f0', 'blue': '#00f'}
# del color["green"]
# print(color)
# #Q-6
# info={'Math': 90, 'Science': 85, 'English': 88}
# for  key,value in info.items():
#     print(key,value)
# #Q-7
# student={'name': 'Arun', 'age': 20}
# print(student.get("city","unknow"))
# #Q-8
# info={'book': 120, 'pen': 15, 'bag': 500}
# total=0
# for key,value in info.items():
#     print(key,value)
#     total+=value
# print("total price:",total)
# #Q-9
# info1={'a': 1, 'b': 2}
# info2={'b': 5, 'c': 3}
# result=info1|info2
# print(result)
# #Q-10
# words=["apple" ,"pear" ,"apple" ,"mango", "pear", "apple"]
# count = {}
# for word in words:
#     if word in count:
#         count[word] += 1
#     else:
#         count[word] = 1
# print(count)
# #Q-11
# students = {'Asha': 82, 'Ravi': 95, 'Mina': 88}
# max_marks = 0
# topper = ""
# for name, marks in students.items():
#     if marks > max_marks:
#         max_marks = marks
#         topper = name
# print(topper, max_marks)
# ##Q-12
# info={'Asha': {'Math': 90, 'Science': 85}, 'Ravi': {'Math': 78, 'Science': 92}}
# print(info["Ravi"]["Science"])
# ##Q-13
# info={'Asha': 101, 'Ravi': 102, 'Mina': 103}
# new={}
# for key,value in info.items():
#     new[value]=key
# print(new)
# #Q-14
      
 ##Q-15
# students={'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
# new={}
# for key,value in students.items():
#     for name in value:
#         if name not in new:
#             new[name]=[]
#         new[name].append(key)
# for key,value in sorted(new.items()):
#     print(key,end=" ")
#     print(",".join(value))            
