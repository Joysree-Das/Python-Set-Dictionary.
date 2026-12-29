#dictionary  in python
#it is a data stuctures that stores information in the form of key:value pairs
#key can be any data type without list because list is mutable


info = {
    "key" : "value",
    "name" : "joysree",
    "age" : 23,
    "isAdult" : True,
    "price" : 45.6,
    "marks" : [12,23,45,67],
    "subject" : ("C","C++","java"),
    96:69
}
print("The dictiionary is: ",info)
print(type(info))


#dictionary is mutable that means it suppports item assignments


#accessing values of dictionary
print(info["name"])
print(info["age"])
print(info[96])
print(info["subject"])


#item assignment is dictionary
info["name"] = "oishee"
info["age"] = 25
print("The new dictionary: ",info)

#we can also assign a new key:value pair
info["surname"] = "Das"
print(info)

#empty dictionary
null_dict = {}
print(null_dict)

#nested dictionary
student = {
    "name" : "rahul kumar",
    "subjects" : {
        "phy" : 34,
        "chem" : 35,
        "math" : 20
    },
    "age" : 26,
    "surname" : "das"
}

print(student)
print(student["name"])
print(student["subjects"])
print(student["subjects"]["chem"])

#methods in dictionary
myDict = {
    "name" : "joysree",
    "age" : 23,
    "marks" : 3.50
}
print(myDict)

print(len(myDict))   #the length of the dict/number of keys
print(myDict.keys())  #returns all the keys of the dictionary
print(myDict.values())  #return all the values of the dictionary
print(myDict.items())  #returns all (key,value) pairs as tuple
print(myDict.get("age"))  #returns the value of the key
myDict.update({"city" : "Dhaka"})  #insert item into the dictionary
print(myDict)


#set in python

collection1 = {1,2,3,4}
print("The set is: ",collection1)
print(type(collection1))

collection2 = {1,2,3,3,3,"hello","world","world"}
print(collection2)
#set ignores the duplicate items

print(len(collection1))
print(len(collection2))


#empty set
collection3 = set()
print(type(collection3))



#methods in set
collection4 = {1,2,3,4}
print(collection4)
collection4.add(5)  #add a value into the set
print(collection4)
collection4.remove(2)  #remove an item from the set
print(collection4)


collection5 = {1,2,3,4}
collection5.clear()  #make empty the set
print(collection5)

collection6 = {1,2,3,4}
collection6.pop()  #removes a random value
print(collection6)


set1 = {1,2,3}
set2 = {3,4,5}
print(set1.union(set2))   #combine the item of both set and return a new set
print(set1.intersection(set2))   #take the common item from 2 set and return a new


#practice questions
dict1 = {
    "tabel" : ["a pice of furniture","list of facts & figure"],
    "cat" : "a small animal"
    }
print("The dictionary is: ",dict1)


set3 = {"python","java","C++","python","javascript","java","python","java","C++","C"}
numOfClassRoom = len(set3)
print("The number of class room",numOfClassRoom)

#write a program to enter the marks of 3 subjects from the user and store them into a dictionary. starts with an empty dictionary and add one by one use subject name as key and marks as values
mark1 = int(input("Enter mark1: "))
mark2 = int(input("Enter mark2: "))
mark3 = int(input("Enter mark3: "))

subjects = {}
subjects.update({"physics" : mark1})
subjects.update({"chemistry" : mark2})
subjects.update({"math" : mark3})
print("The dictionary is: ",subjects)
print(type(subjects))

#figure out a way to store 9 & 9.0 as separate values in the set
value = {9,str(9.0)}
print(value)