# # Creating a Class and objects 
# # class Student: is a class and s1 , s2 are objects 
# class Student:
#     pass

# s1 = Student()
# s2 = Student()

# s1.name = "Prachi"
# s1.age = 21

# s2.name = "Rohan"
# s2.age = "23"

# print(s1.name)
# print(s1.age)

# print(s2.name)
# print(s2.age)

# Method
# A function defined inside a class is called a method.
# When we write s1.display(), Python automatically sends the s1 object to the method. We need self to receive that object.
class Student:
    def display(self):
        print("Hello")

s1 = Student()
s1.display()