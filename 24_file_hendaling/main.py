##Q-1
# file = open("24_file_hendaling/student.txt", "w")
# file.write("Rahul")
# file.close()
##Q-2
# # file = open("24_file_hendaling/message.txt", "r",encoding="utf-8")
# data = file.read()
# print(data)
# file.close()
##Q-3
# # file = open("24_file_hendaling/subject.txt", "r",encoding="utf-8")
# print(file.readline(),end="")
# print(file.readline(),end="")
# file.close()
##Q-4
# file = open("24_file_hendaling/colors.txt", "r",encoding="utf-8")
# print(file.readlines())
# file.close()
##Q-5
# file = open("24_file_hendaling/students.txt", "a",encoding="utf-8")
# file.write("\nAmit")
# file.close()
##Q-6
# with open("24_file_hendaling/notes.txt", "r") as file:
#     lines = file.readlines()
#     count = len(lines)
# print("Total lines:", count)
##Q-7
# with open("24_file_hendaling/story.txt", "r") as file:
#     data = file.read()
#     words = data.split()
#     count = len(words)
# print("Total words:", count)
##Q-8
# with open("24_file_hendaling/marks.txt", "w") as file:
#     total = 240
#     count = 3
#     file.write("Student Marks Report\n")
#     file.write("Total: " + str(total) + "\n")
#     if count > 0:
#         file.write("Average: " + str(total / count) + "\n")
#     else:
#         file.write("No marks available\n")
##Q-9
# with open("24_file_hendaling/destination.txt", "x", encoding="utf-8") as file:
#     file.writelines(["Learning Python\n","\n","File handling is useful"])
##Q-11
# with open("24_file_hendaling/numbers.txt", "x") as file:
#     with open("even.txt", "w") as even:
#         with open("odd.txt", "w") as odd:
#             for line in file:
#                 line = line.strip()
#                 if line == "":
#                     continue
#                 num = int(line)
#                 if num % 2 == 0:
#                     even.write(str(num) + "\n")
#                     print("Even:", num)
#                 else:
#                     odd.write(str(num) + "\n")
#                     print("Odd:", num)
# print("Files created successfully!")
##Q-12
# file = open("24_file_hendaling/raw.txt", "r", encoding="utf-8")
# print(file.read())
# with open("24_file_hendaling/clen.txt","x",encoding="utf-8") as file:
#     file.writelines(["python\n","git\n","HTML"])
#     print("file create successfully")
# file.close()
##Q-13
# with open('24_file_hendaling/message1.txt', 'r', encoding='utf-8') as file:
#     count = 0
#     for line in file:
#         if "python" in line:
#             count += 1
#     print("Occurrences:",count)
##Q-14
# with open("24_file_hendaling/marks1.txt","r",encoding="utf-8") as file:
#     print(file.read())
#     count=0
#     with open("24_file_hendaling/result.txt","x",encoding="utf-8")as file:
#         file.writelines(["Rahul pass\n","Priya Fail\n","Amit pass\n","Neha pass"])
##Q-15
# with open("24_file_hendaling/diary.txt","a",encoding="utf-8")as file:
#     file.write("\nDay 2: Learned file handling")

