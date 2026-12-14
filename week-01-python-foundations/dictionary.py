# values are stored in key value pairs
# ordered, changeable, and does not allow duplicates

thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}

thisdict.update({"year": 2020}) # updates the value of the key "year" to 2020

thisdict.update({"color": "red"}) # adds a new key-value pair to the dictionary

thisdict.pop("model") # removes the key-value pair with the key "model"

thisdict.popitem() # removes the last inserted key-value pair from the dictionary

del thisdict["brand"] # removes the key-value pair with the key "brand"

for x, y in thisdict.items():
  print(x, y) # prints the key and value of each item in the dictionary

# WE cannot copy a dictionary using the assignment operator, as it will only create a reference to the original dictionary. To create a copy of a dictionary, we can use the copy() method or the dict() constructor. 

mydict = thisdict.copy() # creates a copy of the dictionary using the copy() method