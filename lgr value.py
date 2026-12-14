a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
d = int(input("Enter fourth number: "))

if a >= b and a >= c and a >= d:
    print("First number is largest:", a)

elif b >= a and b >= c and b >= d:
    print("Second number is largest:", b)

elif c >= a and c >= b and c >= d:
    print("Third number is largest:", c)

else:
    print("Fourth number is largest:", d)  