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
##Q-10
