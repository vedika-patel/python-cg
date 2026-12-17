##Q-1
# import csv
# with open("24_csv_json/student.csv","r",encoding="utf-8")as file:
#    reader=csv.DictReader(file)
#    for row in reader:
#       print(row["name"]+": "+row["marks"])
##Q-2
# import csv
# with open("24_csv_json/product.csv","w",encoding="utf-8",newline="")as file:
#     write=csv.writer(file)
#     write.writerow(["name","price"])
#     write.writerows( [["Pen", 10], ["Notebook", 50], ["Pencil", 5]])
##Q-3
# import csv
# with open("24_csv_json/employ.csv","a",encoding="utf-8", newline="")as file:
#     write=csv.writer(file)
#     write.writerow([[103,"Amit"]])
##Q-4
# import json
# with open('24_csv_json/student.json', 'r', encoding='utf-8') as file:
#     student = json.load(file)
#     print("Name:",student["name"])
#     print("Age:",student["age"])
#     print("Course:",student["course"])
##Q-5
# import json
# with open("24_csv_json/profile.json","r",encoding="utf-8")as file:
#     profile=json.load(file)
#     print(profile)
##Q-6
# import csv

# total = 0
# count = 0
# with open('24_csv_json/marks.csv', 'r', encoding='utf-8', newline='') as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         marks = int(row['marks'])
#         total += marks
#         count += 1
# print('Total:', total)
# print('Average:', total / count)
##Q-7
# import csv
# with open('24_csv_json/student1.csv', 'r', encoding='utf-8', newline='') as file:
#     reader = csv.DictReader(file)
#     with open('24_csv_json/passed.csv', 'w', encoding='utf-8', newline='') as file:
#      writer = csv.writer(file)
#     for row in reader:
#      if int(row['marks'] )>= 40:
#       print(row['name'], row['marks'])

    


