#Problem 1
set={4, 2 ,4 ,7}
print(set)
#Problem 2
set={1,3,5,7}
print(5 in set)
print(2 in set)
#Problem 3
set={2,4,6}
set.add(8)
print(set)
#Problem 4
set={10,20,30,40}
set.remove(20)
print(set)
#Problem 5 
color={"red","blue","red","green","blue"}
print(color)
#Problem 6 
set1={1,2,3}
set2={3,4,5}
print(set1|set2)
# Problem 7
A={2,4,6,8}
B={1,2,3,4}
print(A & B)
#Problem 8
A={1,2,3,4}
B={3,4,5}
print(A-B)
print(B-A)
#Problem 9 
A={1,2,3,4}
B={3,4,5,6}
print(A^B)
#Problem 10
numbers = {5, 10, 15, 20}
remove_values = [10, 25]
for value in remove_values:
    numbers.discard(value)
print(numbers)
#Problem 11 
set1 = {101, 102, 103, 104, 105}
set2 = {103, 104, 105, 106, 107}
common_ids = set1.intersection(set2)
print(len(common_ids))
#Problem 12
A={1,2,3,4}
B={3,4,5,6}
print(A-B)
print(B-A)
#Problem 13
group1 = {"Asha","Ben","Dev"}
group2 = {"Ben","Cara","Dev","Eill"}
print(len(group1|group2))
#Problem 14
required_skills = {"Python", "SQL", "Git"}
candidate_skills = {"Python", "Git", "HTML"}
missing_skills = required_skills - candidate_skills
print(missing_skills)
#Problem 15
set1 = {1, 2, 3, 4}
set2 = {2, 3, 5}
set3 = {3, 4, 6}
result = ((set1 & set2) | (set2 & set3) | (set1 & set3)) - (set1 & set2 & set3)
print(result)