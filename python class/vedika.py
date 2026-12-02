# numbers = [10, 20, 30,20, 50, 60, 70, 80]
# print(numbers.index(20))
# print(numbers)
# numbers.sort()
# print(numbers)
# numbers.reverse()
# print(numbers)
# numbers.append(40)
# print(numbers)
# # numbers.append([100,400])
# # print(numbers)
# # numbers.insert(2,50)
# # print(numbers)
# # numbers.extend([90,200])
# # print(numbers)
# # numbers.remove(40)
# # print(numbers)
# # numbers.pop()
# # print(numbers)
# # numbers.pop(2)
# # print(numbers)
# # del numbers[0:2:1]
# # print(numbers)
# # numbers.clear()
# # print(numbers)
# numbers = [30, 10, 20, 10]
# print(numbers.count(10))  # 2
# print(numbers.index(20))  # 2
# numbers.sort()
# print(numbers)            # [10, 10, 20, 30]
# numbers.reverse()
# print(numbers)            # [30, 20, 10, 10]
# fruits = ["apple", "banana", "mango"]
# print("banana" in fruits)      # True
# print("grapes" in fruits)      # False
# print("grapes" not in fruits)  # True
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
for row in range(len(matrix)):
    for col in range(len(matrix[row])):
        print(matrix[row][col], end=" ")
    print()
