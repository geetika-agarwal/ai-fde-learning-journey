thistuple = ("kiwi", "orange", "banana", "cherry", "mango")
if "banana" in thistuple:
    print("Yes, 'banana' is in the fruits tuple")

# Change values in a tuple
x = ("apple", "banana", "cherry")
y = list(x)
y[1] = "kiwi"
x = tuple(y)

# Add tuple to a tuple
thistuple = ("kiwi", "orange", "banana", "cherry")
y = ("pineapple",)

thistuple += y

# Unpack a tuple
fruits = ("apple", "banana", "cherry")
(green, yellow, red) = fruits

print(green) # apple
print(yellow) # banana
print(red) # cherry

fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")
(green, yellow, *red) = fruits

print(green) # apple
print(yellow) # banana
print(red) # ['cherry', 'strawberry', 'raspberry']

fruits = ("apple", "mango", "papaya", "pineapple", "cherry")
(green, *tropic, red) = fruits

print(green) # apple
print(tropic) # ['mango', 'papaya', 'pineapple']
print(red) # cherry

# Multiple tuple
fruits = ("apple", "banana", "cherry")
mytuple = fruits * 2

print(mytuple) # ('apple', 'banana', 'cherry', 'apple', 'banana', 'cherry')

# Count items in a tuple
thistuple = ("apple", "banana", "cherry", "apple")
print(thistuple.count("apple")) # 2