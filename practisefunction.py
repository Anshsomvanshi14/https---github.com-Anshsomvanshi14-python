# WAF to print the lenght of a list. (list is the parameter)

#WAF to print element of a list in  a single line.(list is the parameter)

#WAF to find the factorial of n. (n is the parameter)

#WAF to convert USD to INR



#1 
# cities = ["pune", "goa", "UP", "uttrakhand", "HP"]
# heroes = ["thor", "iron-man", "superman", "batman"]

# def print_len(list):
#     print(len(list))

# print_len(cities)
# print_len(heroes)



#2
# cities = ["pune", "goa", "UP", "uttrakhand", "HP"]
# heroes = ["thor", "iron-man", "superman", "batman"]

# def print_len(list):
#     print(len(list))

# def print_list(list):
#     for item in list:
#         print(item, end=" ")

# print_len(heroes)
# print()


#3
# n = 6 
# fact = 1
# for i in range(1, n+1):
#     fact *= i
# print(fact)

#directly
def cal_fact(n):
    fact = 1
    for i in range(1, n+1):
        fact *= i
        print(fact)

cal_fact(6)


#4 
def converted(usd_val):
    inr_val = usd_val * 91
    print(usd_val, "USD =", inr_val, "Inr")

converted(10)
    
    
    
