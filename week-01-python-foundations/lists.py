thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]

# accessing list
print(thislist[2: 5]) # Returns 3rd, 4th and 5th items

print (thislist[:4]) # Returns 0, 1, 2,, 3 index values

print(thislist([2:])) # returns from cherry till end

print(thislist[-4:-1]) # returns orange, kiwi, melon

###############################################################################################################

#changing the values
thislist[1:3] = ['blackcurrent', 'watermelon'] # Changes banana and cherry

thislist[1:2] = ['blackcurrent', 'watermelon'] # replaces banana and adds values in 1st and 2nd indices

thislist[1:] = ['watermelon'] # removes all the remaining indices and addes it in 1st index

thislist.insert(2, 'watermelon') # inserts the value in the second index and shifts the values to right

###############################################################################################################

# Add items to list

thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)

thislist = ["apple", "banana", "cherry"]
thistuple = ("kiwi", "orange") # can extensd with tuple, set or dictionary
thislist.extend(thistuple)

###############################################################################################################

# Remove items from list

thislist.remove('banana') # removes first occurence of item and shifts the remaining

thislist.pop(1) # removes the item at index 1

del thislist[1] # removes the item at index 1

del thislist # deletes the list

thislist.clear() # removes all items from list leaving an empty list

###############################################################################################################

# Looping through list

for item in thislist:
    print(item)

for i in range(len(thislist)):
    print(thislist[i])

[print(x) for x in thislist]

#############################################################################################################

# List Comprehension

# a new list, containing only the fruits with the letter "a" in the name
[x for x in thislist if "a" in x]

# Set all values in the list to one value
newList = ["hello" for x in thislist]

# Return "orange" instead of "banana":
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]

newlist = [x if x != "banana" else "orange" for x in fruits]

print(newlist)

#########################################################################################################

# Sort the list using in-built methods

thislist.sort() # sorts in ascending order

thislist.sort(reverse = True) # sorts in descending order

def myfunc(n):
  return abs(n - 50)

thisList = [100, 50, 65, 82, 23]
thisList.sort(key = myfunc) # sorts the list based on how close the number is to 50

thisList = ["banana", "Orange", "Kiwi", "cherry"]
thisList.sort(key = str.lower) # sorts the list without considering case sensitivity

thisList.reverse() # reverses the order of the list

##########################################################################################################

# Copying a list
thislist = ["apple", "banana", "cherry"]
thislist2 = thislist.copy() # copies the list to another variable

thislist2 = list(thislist) # copies the list to another variable

thislist2 = thislist[:] # copies the list to another variable