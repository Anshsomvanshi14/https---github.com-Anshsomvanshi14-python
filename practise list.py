#WAP TO ASK THE USER TO ENTER NAMES OF THEIR 3 FAV MOV & STORE IN A LIST
movies = []
mov1 = input("enter 1st movie: ")
mov2 = input("enter 2nd movie: ")
mov3 = input("enter 3rd movie: ")

movies.append(mov1)
movies.append(mov2)
movies.append(mov3)

print(movies)

#DIRECT BHI KAR SAKTA HAI 

movies = []
movies.append(input("enter 1st movie: "))
movies.append(input("enter 2nd movie: "))
movies.append(input("enter 3rd movie: "))

print(movies)


# WAP TO CHECK IF A LIST CONTAINS A PALINDROME OF ELEMENT .(HINT: USE COPY()METHOD)
#[1,2,3,2,1]     [1,"abc","abc"1]

#palindrome ka matalab ko aga aur picha sa same ho EXample = "ma'ma", "racecar"

list1 = [1, 2, 1]
list2 = [1, 2, 3]

copy_list1 = list1.copy()
copy_list1.reverse()

if(copy_list1 == list1):
    print("palindrone")
else:
    print("Not palindrome")    

#WAP to count the number of student with the "A" grade in the following tuple.

grade = ("C", "D", "A", "B", "B", "A", "A")
print(grade.count("A")) 

#Store the above values in a list & sort them from "A" to "D" / a to d meanind asending to desending 
grade = ["C", "D", "A", "A", "B", "B", "A"]
grade.sort()
print(grade)
