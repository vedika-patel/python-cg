# #Q-1
# import csv
# with open("24_csv_json/student.csv","r",encoding="utf-8")as file:
#    reader=csv.DictReader(file)
#    for row in reader:
#       print(row["name"]+": "+row["marks"])
# #Q-2
# import csv
# with open("24_csv_json/product.csv","w",encoding="utf-8",newline="")as file:
#     write=csv.writer(file)
#     write.writerow(["name","price"])
#     write.writerows( [["Pen", 10], ["Notebook", 50], ["Pencil", 5]])
# #Q-3
# import csv
# with open("24_csv_json/employ.csv","a",encoding="utf-8", newline="")as file:
#     write=csv.writer(file)
#     write.writerow([[103,"Amit"]])
# #Q-4
# import json
# with open('24_csv_json/student.json', 'r', encoding='utf-8') as file:
#     student = json.load(file)
#     print("Name:",student["name"])
#     print("Age:",student["age"])
#     print("Course:",student["course"])
#Q-5
# import json
# profile = {
#     "name": "Ravi",
#     "skills": ["Python", "Git"],
#     "active": True
# }
# with open("24_csv_json/profile.json", "w") as file:
#     json.dump(profile, file, indent=4)
#Q-6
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
#Q-7
# import csv
# with open('24_csv_json/student1.csv', 'r', encoding='utf-8', newline='') as file:
#     reader = csv.DictReader(file)
#     with open('24_csv_json/passed.csv', 'w', encoding='utf-8', newline='') as file:
#      writer = csv.writer(file)
#     for row in reader:
#      if int(row['marks'] )>= 40:
#       print(row['name'], row['marks'])
##Q-8
# import csv
# product_name = input("Enter product name: ")
# found = False
# with open("24_csv_json/product1.csv", "r") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         if row["name"].lower() == product_name.lower():
#             print(f'{row["name"]}: {row["price"]}')
#             found = True
#             break
# if not found:
#     print("Product not found")
##Q-9
# import json
# with open('24_csv_json/students.json', 'r', encoding='utf-8') as file:
#     students = json.load(file)
# for student in students:
#     if student['marks'] >= 90:
#         print(student['name'], student['marks'])
##Q-10
# import json
# product_id = int(input("enter the product_id:"))
# new_quantity = int(input("enter the new_quantity:"))
# with open("24_csv_json/inventory.json", "r",encoding="utf-8") as file:
#     data = json.load(file)
# found = False
# for product in data:
#     if product["id"] == product_id:
#         product["quantity"] = new_quantity
#         found = True
#         break
# if found:
#     with open("24_csv_json/inventory.json", "w",encoding="utf-8") as file:
#         json.dump(data, file, indent=4)
# else:
#     print("Product not found")
##Q-11
# import csv
# import json
# students = []
# with open("24_csv_json/students1.csv", "r") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         student = {
#             "name": row["name"],
#             "marks": int(row["marks"])
#         }
#         students.append(student)
# with open("24_csv_json/students1.json", "w") as file:
#     json.dump(students, file, indent=4)
# print("CSV converted to JSON successfully!")        
##Q-12
# import json
# import csv
# with open("24_csv_json/employees.json","r",encoding="utf-8")as file:
#     data=json.load(file)
# with open("24_csv_json/employees.csv","w",encoding="utf-8",newline="")as file:
#     writer = csv.DictWriter(file, fieldnames=["id", "name", "department"])
#     writer.writeheader()
#     writer.writerows(data)
##Q-13
# import csv
# import json
# summary = {}
# with open("24_csv_json/emoplyees1.csv", "r") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         department = row["department"]
#         salary = int(row["salary"])
#         if department not in summary:
#             summary[department] = {
#                 "count": 0,
#                 "total_salary": 0
#             }
#         summary[department]["count"] += 1
#         summary[department]["total_salary"] += salary
# with open("24_csv_json/summary.json", "w") as file:
#     json.dump(summary, file, indent=4)
##Q-14
# import json
# import csv
# with open("24_csv_json/results.json", "r") as file:
#     students = json.load(file)
# with open("24_csv_json/report.csv", "w", newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["name", "total", "average", "result"])
#     for student in students:
#         name = student["name"]
#         marks = student["marks"]
#         total = sum(marks.values())
#         average = total / len(marks)
#         if all(mark >= 40 for mark in marks.values()):
#             result = "Pass"
#         else:
#             result = "Fail"
#         writer.writerow([name, total, f"{average:.2f}", result])
##Q-15
# import json
# import csv
# with open("24_csv_json/products.json", "r") as file:
#     products = json.load(file)
# report = {}
# total_revenue = 0
# with open("24_csv_json/sales.csv", "r") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         product_id = row["product_id"]
#         quantity = int(row["quantity"])
#         name = products[product_id]["name"]
#         price = products[product_id]["price"]
#         if product_id not in report:
#             report[product_id] = {
#                 "name": name,
#                 "quantity_sold": 0,
#                 "revenue": 0
#             }
#         report[product_id]["quantity_sold"] += quantity
#         revenue = price * quantity
#         report[product_id]["revenue"] += revenue
#         total_revenue += revenue
# with open("24_csv_json/sales_report.json", "w") as file:
#     json.dump({
#         "products": report,
#         "total_revenue": total_revenue
#     }, file, indent=4)
    

    
    



    


