
#write a program to create a set and perform the following operations on that set- 1. 
#Create a set with integer elements 2. Create a set with mixed data type elements 3. 
# Create another set with elements - 1, 2, 3, 4, 3, 2 4. Create a set from a list with elements - [1, 2, 3, 2] 5. 
#Print the set after removing the first element from this set - [0, 1, 3, 4, 5]

a = {1,2}

print(a)

b = {1, 2.0, "a", "b", 37, 42.1}
print(b)
c = { 1,2,3,4,3,2,4}
print(c)
d = { 1,2, 3, 2}
print(d)
e = { 0, 1,3, 4, 5}

e.remove(0)

print(e)