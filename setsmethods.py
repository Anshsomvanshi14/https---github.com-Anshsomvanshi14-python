#set.add(el)  #add an element

# set.remove(el) #removes the elem an 

#set.clear() #empties the set 

#set.pop() #remove a random value

#set.union(set2) #combines both set values & return new 

#set.intersection(set2) # combines common values & returns new 



collection = set()
collection.add(1)
collection.add(2)
collection.add(2)

collection.remove(1)
print(collection) 


#kisi ko bhi pass kar sakta hai 
collection = set()
collection.add(1)
collection.add("ansh somvanshi") #string
collection.add((2, 4, 4)) #tuple


print(collection) 



#clear

collection = set()
collection.add(1)
collection.add(2)
collection.add("ansh")
collection.add((1, 2, 3))

collection.clear()
print(len(collection))


#pop  randomly pick karna 

collection = {"ansh", "prashant", "tanishq", "rn"}

print(collection.pop())
print(collection.pop())


#union 

set1 = {1, 2, 3}
set2 = {2, 3, 4}

print(set1.union(set2)) #{1, 2, 3, 4}
print(set1)
print(set2)

#intersection commom 
set1 = {1, 2, 3}
set2 = {2, 3, 4}

print(set1.union(set2)) #{2, 3 }
print(set1)
print(set2)
