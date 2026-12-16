class MyClass:
    x = 5

p1 = MyClass()
print(p1.x)

del p1

# __init__() method
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p1 = Person("Emil", 36)
print(p1.name)
print(p1.age)

# __str__() method
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name} ({self.age})"

p1 = Person("Emil", 36)
print(p1) # prints Emil (36)