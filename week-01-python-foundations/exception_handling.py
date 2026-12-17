# Simple try expect block
try:
    print(x) # pyright: ignore[reportUndefinedVariable]
except:
    print("An exception occurred")

try:
    print(x) # pyright: ignore[reportUndefinedVariable]
except NameError:
    print("Variable x is not defined")
except:
    print("Something else went wrong")

# Else block
try:
    print("Hello")
except:
    print("Something went wrong")
else:
    print("Nothing went wrong")

# Finally block
try:
    print("Hello")
except:
    print("Something went wrong")
finally:
    print("The 'try except' is finished")

# raising an exception
x = -1

if x < 0:
    raise Exception("Sorry, no numbers below zero")