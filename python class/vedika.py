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
