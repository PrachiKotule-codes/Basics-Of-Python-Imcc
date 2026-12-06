# # A constructor is a special method that runs automatically when we create an object.
# class Student:
#     def __init__(self, name , age):
#         self.name = name
#         self.age = age

# s1 = Student("Prachi", 21)
# s2 = Student("Rohan", 23)

# print(s1.name)
# print(s1.age)

# print(s2.name)
# print(s2.age)

# # one more easy way to use constructor

# class Student:
#     def __init__(self , name , age):
#         self.name = name
#         self.age = age

# s1 = Student("Prachi",21)
# s2 = Student("Rohan", 23)
# Practice Program : 1
# Question: Write a Python program to create a class Employee with a parameterized constructor to initialize employee ID, name and salary. Create an object and display its details.

# class Employee:
#     def __init__(self, emp_id, name, salary):
#         self.emp_id = emp_id
#         self.name = name
#         self.salary = salary
#         pass

# e1 = Employee(101, "Prachi", 25000)

# print("Employee ID :", e1.emp_id)
# print("Employee name :", e1.name)
# print("Employee salary :",e1.salary)

# Practice Program : 2
# Question: Create a class called Book.

# class Book:
#     def __init__(self, title , author , price):
#         self.title = title
#         self.author = author
#         self.price = price
#         pass

# b1 = Book("Python Baiscs", "James", 450)
# b2 = Book("Data Structures", "Robert", 500)

# print("Book Title: ", b1.title)
# print("Book author: ", b1.author)
# print("Book Price: ", b1.price)

# print("\nBook Title: ", b2.title)
# print("Book author: ", b2.author)
# print("Book Price: ", b2.price)


# Question: Create a class called Mobile with the following requirements:
# By suing display no constructor
# class Mobile:
#     def display(self):
#         print("Mobile Brand:", self.brand)
#         print("Mobile Model:", self.model)
#         print("Mobile Price:", self.price)

# m1 = Mobile()
# m2 = Mobile()

# m1.brand = "Samsumg"
# m1.model = "Galaxy S23"
# m1.price = 65000

# m2.brand = "Apple"
# m2.model = "I Phone 16"
# m2.price = 75000


# m1.display()
# print()
# m2.display()


# By using constructor

# class Mobile:
#      def __init__(self, brand , model , price):
#          self.brand = brand
#          self.model = model
#          self.price = price
#          pass

# m1 = Mobile("Samsung", "Galaxy S23", 65000)
# m2 = Mobile("Apple", "I phone 17", 75000)

# print("Brand: ", m1.brand)
# print("Book Model: ", m1.model)
# print("Book Price: ", m1.price)
