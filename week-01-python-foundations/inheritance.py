class Person:
    def __init__(self, fname, lname):
        self.fname = fname
        self.lname = lname

    def printname(self):
        return (self.fname , self.lname)

# To inherit the Person class, send it as parameter to the child class
class Student(Person):
    def __init__(self, fname, lname, graduationyear):
        super().__init__(fname, lname)
        self.graduationyear = graduationyear

    def printStudentDetails(self):
        print(super().printname(), self.graduationyear)

