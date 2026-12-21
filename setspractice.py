#1#store following word meaning in a python dictionary :
#table : "a piece of funrniture", "list of facts & figure"
#cat : "a small animal"

#2 your are given a list of subject for student .Assume one classroom is required for 1 
#subject. How many classroom are needed by all student.
#"python" "java" "c++" "python" "javascript",
#"java" "python" "java" "c++" "c"

#1
# dictionary = {
#     "cat" : "a small animal",
#     "table" : ["a piece of furniture", "list of facts & figure"]
# }

# print(dictionary)


# #2


# subject = {
#     "python", "java", "c++", "python", "javascript", "java",
#     "python", "java", "c++", "c"
# }

# print(len(subject))







# """wap to enter marks of 3 subject form the user and store 
# themin a dictionary.start with an empty dictionary & add one by one. 
# use subject name as key & marks as value"""

# """figure out a way to store 9 & 9.0 as seprate value in the set.
# (you can take help of bulit-in data types)"""


# #1# 
# marks = {}

# x = int(input("enter phy :"))
# marks.update({"phy" : x})

# x = int(input("enter math :"))
# marks.update({"math" : x})

# x = int(input("enter chem :"))
# marks.update({"chem" : x})

# print(marks)


#2#
values = {
    ("float", 9.0),
    ("int", 9)

}
print(values)
