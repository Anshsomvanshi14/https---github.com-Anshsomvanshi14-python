#wap to find the sum of first n number.(using while)

#wap to find the factorial of first n number.(using for)

n = 7


sum = 0
for i in range(1, n+1):
    sum += i

print("total sum =", sum)





n = 7
sum = 0
i = 1
while i <= n:
    sum += i
    i += 1

print("total sum =", sum) # for loop


#ans2
n = 5
fact = 1
i = 1
while i <= n:
    fact*= i
    i += 1

print("factorial =", fact)

#using while
n = 5 
fact = 1

for i in range(1, n+1):
    fact *= i

print("factorial =", fact)



