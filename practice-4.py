#Create a dictionary containing a student's name, age, department, and CGPA.
student = {
    "name" : "joysree",
    "age" : 23,
    "department" : "CSE",
    "CGPA" : 3.73
}

#Print all the keys and values of a dictionary separately.
print(student.keys())
print(student.values())


#Access a specific value from a dictionary using its key.
print(student["name"])
print(student["CGPA"])
print(student["age"])


#Add a new key-value pair to an existing dictionary.
student.update({"isAdult" : True})
print(student)

#Update the value of an existing key.
student["name"] = "oishee"
print(student)

#Remove a specific key.
del student["isAdult"]
print(student)

#Find the total number of items.
dict1 = {
    "name" : "oishee",
    "age" : 23,
    "isMarried" : False
}
length = len(dict1)
print(length)

#Check whether a specific key exists.
if "name" in dict1:
    print("key exists")
else:
    print("key doesn't exists")


#Calculate the sum of all values.
dict2 = {
    "mark1" : 23,
    "mark2" : 34,
    "mark3" : 45
}

total = sum(dict2.values())
print("The sum is: ",total)


#Find the key that contains the maximum value.
maximum = max(dict2.keys())
print(maximum)


#Merge two dictionaries.
dict3 = {
    "num1" : 12,
    "num2" : 13
}
dict4 = {
    "num3" : 14,
    "num4" : 15
}

dict3.update(dict4)
print(dict3)


#Create a set and print all elements.
set1 = {1,2,3,4}
print(set1)

#Add a new element to a set.
set1.add(5)
print(set1)

#Remove a specific element using remove().
set1.remove(1)
print(set1)


#Find the total number of elements.
set2 = {1,2,3,4,5}
print(len(set2))


#Check whether a specific element exists.
if 4 in set2:
    print("Exists")
else:
    print("not")


#Find the union of two sets.
set3 = {1,2,3,4}
set4 = {4,5,6,7}

result1 = set3.union(set4)
print(result1)


#Find the intersection of two sets.
print(set3.intersection(set4))


#Find the difference between two sets.
print(set3.difference(set4))


#Find the symmetric difference.
print(set3.symmetric_difference(set4))


#Check whether two sets are equal.
if(set3 == set4):
    print("equal")
else:
    print("not equal")


#Check whether one set is a subset of another.
set6 = {1,2}
set7 = {1,2,3}
if set6.issubset(set7):
    print("subset")
else:
    print("not")


#Find common elements between two lists using sets.
list1 = [1,2,3,4,5]
list2 = [4,5,6,7,8]

set10 = set(list1)
set20 = set(list2)

print(set10.intersection(set20))