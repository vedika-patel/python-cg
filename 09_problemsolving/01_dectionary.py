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
products = {
    "Pen": 10,
    "Notebook": 50,
    "Bag": 700,
    "Bottle": 250,
    "Mouse": 550,
}
# Example: safe lookup using get() (matches Q6 in your assignment)
item = input("Enter product name: ").strip().title()
price = products.get(item)
if price is not None:
    print(f"{item}: ₹{price}")
else:
    print("Product not found")



