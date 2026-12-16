# Postional-Only Arguments
def my_func(name, /):
    print("Hello ", name)

my_func("emily") # allowed
my_func(name = "emily") # not allowed

# Keyword-Only Arguments
def my_func1(*, name):
    print("Hello ", name)

my_func1(name="emily") # allowed
my_func1("emily") # not allowed

# Combining Positional-only and Keyword-only arguments
def my_func2(a, b, /, *, c, d):
    return a + b + c + d

res = my_func2(10, 20, c = 30, d = 40) # allowed

# Arbitary Arguments - *args = allows a function to accept any number of positional arguments
def arb_arg_func(*args):
    print("Type", type(args))
    print("First argument", args[0])
    print("Second argument", args[1])
    print("Third argument", args[3])

arb_arg_func("emily", "richa", "taylor")

# Arbitary Keyword Arguments - *kwargs = allows a function to accept any number of keyword arguments
def arbkw_arg_fucn(**myvar):
    print(type(myvar))
    print(myvar['name'])
    print(myvar['age'])

arbkw_arg_fucn(name = "emilyy", age = 25)

# Unpacking list with *
def my_func3(a, b, c):
    return a + b + c

numbers = [1, 2, 3]
res = my_func3(*numbers)

# Unpacking dictionary with **
def my_func4(fname, lname):
    return fname + " " + lname

person = { "fname": 'emily', "lname": "Stuart"}
my_func4(**person)

# Global Keyword
x = 300

def myfucn():
    global x
    x = 200

myfucn()

print(x) # returns 200

# Nonlocal keyword
def myfucn1():
    x = "Jane"
    def myfun2():
        nonlocal x
        x = "hello"
    myfun2()
    return x

print(myfucn1()) # prints "hello"

# Simple Decorators
def changecase(func):
    def myinner():
        return func().upper()
    return myinner()

@changecase
def myfunction():
    return "hello, worlD!"

print(myfunction()) # return "HELLO, WORLD!"

# Arguments inside decoratored function
def changecase(func):
    def myinner(*x, **y):
        return func(*x, **y).upper()
    return myinner()

@changecase
def myfucntion2(name):
    return "hello " + name

print(myfucntion2("emily")) # returns "HELLO EMILY"

# Decorator with arguments
def changecase(n):
    def changecase(func):
        def myinner():
            if n == 1:
                a = func.lower()
            else:
                a = func.upper()
            return a

        return myinner
    return changecase

@changecase(1)
def myfunction():
    return "Hello Linus"

print(myfunction()) # prints hello linus as n = 1

# Multiple Decorators
def changecase(func):
    def myinner():
        return func().upper()
    return myinner

def addgreeting(func):
    def myinner():
        return "Hello " + func()
    return myinner

@changecase
@addgreeting
def myFunction():
    return "emily"

print(myFunction()) # print HELLO EMILY

# Lambda Functions: any number of arguments and one expression. Syntax: lambda arguments: expression
x = lambda a: a + 10
print(x(5)) # prints 15

# Using Lambda with map()
numbers = [1, 2, 3, 4]
doubled = list(map(lambda x: x * 2, numbers))
print(doubled) # prints 2, 4, 6, 8

# Using Lambda using filter()
numbers = [1, 2, 3, 4]
odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
print(odd_numbers) # prints 1, 3

# Using Lambda using sorted()
students = [("emily", 25), ("priya", 22), ("alex", 28)]
sorted_students = sorted(students, key=lambda x: x[1])
print(sorted_students)

# Generators
def count_up_to(n):
    count = 1
    while(count <= n):
        yield count
        count += 1

for num in count_up_to(5):
    print(num)