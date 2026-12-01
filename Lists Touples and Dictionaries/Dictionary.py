#Creating a dictionary
dict = { #Defining a dictionary with key-value pairs
    "name" : "Ashu",
    "age" : 20, #Defining the age key with a value of 20
    "city" : "New York"
}
print(dict) # Printing the dictionary
#Methods of dictionary
# Accessing the items of a dictionary
print(dict["name"]) # Printing the value of the name key
#get() method is used to access the value of a key in a dictionary. It takes the key as an argument and returns the value associated with that key. If the key is not found, it returns None or a default value if provided.
print(dict.get("age")) # Printing the value of the age key using the get() method
#to get all the keys of a dictionary, we can use the keys() method. It returns a view object that displays a list of all the keys in the dictionary.
print(dict.keys())
#to get all the values of a dictionary, we can use the values() method. It returns a view object that displays a list of all the values in the dictionary.
print(dict.values())
#to get all the key-value pairs of a dictionary, we can use the items() method
print(dict.items())
#checking if a key exists in a dictionary, we can use the in keyword. It returns True if the key exists in the dictionary, otherwise it returns False.
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
if "model" in thisdict:
  print("Yes, 'model' is one of the keys in the thisdict dictionary")

#Updating a dictionary
#update() method is used to update the values of existing keys or add new key-value pairs to a dictionary. It takes a dictionary as an argument and updates the original dictionary with the key-value pairs from the argument dictionary.
dict.update({"age": 21}) # Updating the value of the age key to 21
#adding value to a dictionary
dict ["country"] = "USA" # Adding a new key-value pair to the dictionary
print(dict) # Printing the updated dictionary
dict.update({"city": "Los Angeles"}) # Updating the value of the city key to Los Angeles
print(dict) # Printing the updated dictionary
dict.pop("name")
print(dict)
dict.popitem() # Removing the last inserted key-value pair from the dictionary
print(dict) # Printing the updated dictionary
del dict["age"] # Removing the age key-value pair from the dictionary
print(dict) # Printing the updated dictionary
dict2 = {
    "NAME" : "Ashu"
}
dict2.clear() # Clearing all the key-value pairs from the dictionary
print(dict2) # Printing the cleared dictionary
for x in dict:
  print(dict[x])

#copying a dictionary
dict3 = dict.copy() # Creating a copy of the dictionary
print(dict3) # Printing the copied dictionary

#Nested dictionaries
myfamily = {
  "child1" : {
    "name" : "Emil",
    "year" : 2004
  },
  "child2" : {
    "name" : "Tobias",
    "year" : 2007
  },
  "child3" : {
    "name" : "Linus",
    "year" : 2011
  }
}

print(myfamily["child2"]["name"])
# clear()	Removes all the elements from the dictionary
# copy()	Returns a copy of the dictionary
# fromkeys()	Returns a dictionary with the specified keys and value
# get()	Returns the value of the specified key
# items()	Returns a list containing a tuple for each key value pair
# keys()	Returns a list containing the dictionary's keys
# pop()	Removes the element with the specified key
# popitem()	Removes the last inserted key-value pair
# setdefault()	Returns the value of the specified key. If the key does not exist: insert the key, with the specified value
# update()	Updates the dictionary with the specified key-value pairs
# values()
#len() for the size of dict
