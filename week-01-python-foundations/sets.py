# Set values are unordered, unindexed, and do not allow duplicate values
# Once the set is created, you cannot change its items, but you can add/remove new items.

thisset = {"apple", "banana", "cherry"}
thisset.add("orange") # add an item to the set

thisset.update({"mango", "grapes"}) # add multiple items to the set
thisset.update(["kiwi", "papaya"]) # add multiple items to the set from a list

# Remove items from a set
thisset.remove("banana") # removes an item from the set, raises KeyError if item does not exist
thisset.discard("banana") # removes an item from the set, does not raise an error if item does not exist
thisset.pop() # removes a random item from the set, raises KeyError if the set is empty
thisset.clear() # removes all items

# Join two sets

a = {"apple", "banana", "cherry"}
b = {"kiwi", "orange"}

c = a.union(b) # returns a new set with all items from both sets and removes duplicates

set1 = {"a", "b", "c"}
set2 = {"c", "d", "e"}

set3 = set1.intersection(set2) # returns a new set with items that are present in both sets

set1 = {"apple", 1,  "banana", 0, "cherry"}
set2 = {False, "google", 1, "apple", 2, True}

set3 = set1.intersection(set2) # returns a new set with items that are present in both sets, but since True and 1 are considered equal, only one of them will be in the result

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1.difference(set2) # returns a new set with items that are present in set1 but not in set2

set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

set3 = set1.symmetric_difference(set2) # returns a new set with items that are present in either set1 or set2 but not in both
