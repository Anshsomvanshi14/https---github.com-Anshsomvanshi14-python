i = 1
while i <= 5:
    print(i)
    if(i == 3):
        break
    i += 1

print("end of loop")


#question 1 print a tuples using breakkeyword 

nums = (1, 4, 9, 25, 16, 36, 49, 64, 81, 100, 36)

x = 36

i = 0
while i < len(nums):
    if(nums[i] == x):
        print("Found at idx", i)
        break
    else:
        print("finding..")

    i += 1

print("end of loop")