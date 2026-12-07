# class Student:
#     def __init__(self , name):
#         self.name = name

#     def display(self):
#         print("Name", self.name)

# class MCA(Student):
#     def __init__(self , name , course):
#         super().__init__(name)
#         self.course = course

#     def display_Student(self):
#         super().display()
#         print("Cousrse:", self.course)


# m1 = MCA("prachi" , "Python")

# m1.display_Student()
        

# Create a parent class Employee with name and salary. Create a child class Manager that inherits Employee. Use super() to initialize parent attributes and display employee details and department.
class Employee:
    def __init__(self, name , salary ):
        self.name = name
        self. salary = salary
    def display(self):
        print("Name:" , self.name)
        print("Salary:" , self.salary)
