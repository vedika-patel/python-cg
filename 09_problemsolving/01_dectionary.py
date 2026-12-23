## Q1. Student Details
# student = {"name": "Mina", "Rollno": 21, "city": "Pune","course":"CSE AI"}
# for key in student:
#     print(key)
# for value in student.values() :
#     print(value)   
##Q2. Key-Value Pairs
# countrie={"INDIA":"Delhi","USA":"Califoniya","LANDON":" England ","australia":" Canberra","kannada":"Bengaluru"}
# for key,value in countrie.items():
#     print(key,":",value)
##Q3. Safe Access
# book = {"title": "Python Basics", "author": "R. Sharma", "price": 450}
# print(book.get("tital","NOt avalible"))
# print(book.get("price"))
##Q4. Clearing a Cart
# cart = {"title": "Python Basics", "author": "R. Sharma", "price": 450,"page":"900"}
# cart.clear()
# print(cart)
##Q5. Total Marks
# student={"math":99,"science":96,"english":90,"sanskrit":97,"s.s":99}
# values = student.values()
# total = sum(values)
# average = total / len(values)
# highest = max(values)
# lowest = min(values)
# print(f"Total Marks: {total}")
# print(f"Average Marks: {average:.2f}")
# print(f"Highest Marks: {highest}")
# print(f"Lowest Marks: {lowest}")
##Q6. Search a Product
# products = {
#     "Pen": 10,
#     "Notebook": 50,
#     "Bag": 700,
#     "Bottle": 250,
#     "Mouse": 550,
# }
# # Example: safe lookup using get() (matches Q6 in your assignment)
# item = input("Enter product name: ").strip().title()
# price = products.get(item)
# if price is not None:
#     print(f"{item}: ₹{price}")
# else:
#     print("Product not found")
##Q7. Check Key and Value
## fruits = {"Apple": 120, "Banana": 50, "Mango": 90}
# for key in fruits:
#     print(key)
# for value in fruits.values():
#     print(value)    
##Q8. Employee Salaries
# salaries = {
#     "Aarav": 55000,
#     "Priya": 38000,
#     "Rohan": 47500,
#     "Neha": 62000,
#     "Vikram": 32000,
# }
# high_earners = 0
# for name, salary in salaries.items():
#     if salary > 40000:
#         print(f"{name}: ₹{salary:,}")
#         high_earners += 1
# print(f"Employees earning more than ₹40,000: {high_earners}")
##Q-9
# numbers = {"a": 11, "b": 24, "c": 37, "d": 48, "e": 50}
# even_keys = []
# odd_keys = []
# for key, value in numbers.items():
#     if value % 2 == 0:
#         even_keys.append(key)
#     else:
#         odd_keys.append(key)
# print("Keys with even values:", ", ".join(even_keys))
# print("Keys with odd values:", ", ".join(odd_keys))
##Q10. Total Revenue Using Two Dictionaries
# price = {"Pen": 10, "Notebook": 50, "Bag": 700, "Bottle": 250}
# quantity_sold = {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}
# total_revenue = 0
# for product, unit_price in price.items():
#     qty = quantity_sold.get(product, 0)
#     revenue = unit_price * qty
#     total_revenue += revenue
#     print(f"{product}: ₹{revenue:,}")
# print(f"Total Revenue: ₹{total_revenue:,}")
# ##Q11. Student Report
# students = {
#     "Aisha": {"Maths": 85, "Science": 96, "English": 78},
#     "Rahul": {"Maths": 62, "Science": 58, "English": 70},
#     "Meena": {"Maths": 95, "Science": 92, "English": 98},
# }
# for name, subjects in students.items():
#     print(f"Student: {name}")
#     for subject, score in subjects.items():
#         print(f"  {subject}: {score}")
#     marks = subjects.values()
#     total = sum(marks)
#     max_total = len(marks) * 100
#     percentage = (total / max_total) * 100
#     print(f"  Total: {total}/{max_total}")
#     print(f"  Percentage: {percentage:.2f}%\n")


    




