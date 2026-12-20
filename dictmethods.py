# #myDict.keys() #returns all keyes  
# student = {
#     "name" : "ansh singh",
#     "subject" : {
#         "phy" : 45,
#         "chem" : 56,
#         "math" : 78,
#     }
# }

# print(list(student.keys()))



# #myDict.values() #return all values
# student = {
#     "name" : "ansh singh",
#     "subject" : {
#         "phy" : 45,
#         "chem" : 56,
#         "math" : 78,
#     }
# }

# print(list(student.values()))


# #myDict.item() #returns all (key, val) pairs as tuples
# student = {
#     "name" : "ansh singh",
#     "subject" : {
#         "phy" : 45,
#         "chem" : 56,
#         "math" : 78,
#     }
# }
# pairs = list(student.items())
# print(pairs[0])    #result tuples ka ander ata hai




# #myDict.get("key") #returs the key according to value
# student = {
#     "name" : "ansh singh",
#     "subject" : {
#         "phy" : 45,
#         "chem" : 56,
#         "math" : 78,
#     }
# }
# print(student["name2"])  #error
# print(student.get("name2")) #no error -> none 

# #error ana ka baad jo code nicha rhya ga wo bhi error ma ana laga ga 


#myDict.update(newDict) #insert the specified item to the dictionary
student = {
    "name" : "ansh singh",
    "subject" : {
        "phy" : 45,
        "chem" : 56,
        "math" : 78,
    }
}

student.update({"city" : "delhi"})
print(student)



