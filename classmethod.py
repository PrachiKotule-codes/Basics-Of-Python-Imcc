# # A class method is a method that works with the class variable or the class itself.
# class Student:
#     college ="IMCC"

#     @classmethod
#     def display_college(cls):
#         print("College:" , cls.college)

# Student.display_college()

# # Static Method 
# # A static method is a method that belongs inside a class but does not require self or cls.

# class Student:
#     @staticmethod
#     def chk_marks(marks):
#         if marks > 30:
#             print("Pass")

#         else:
#             print("Fail")

# Student.chk_marks(75) 


        
# Exam Program
class Student:
    college = "IMCC"

    def __init__(self , name , marks):
        self.name = name
        self.marks = marks

    def display(self):
        print("Name:" ,self.name)
        print("Marks:" , self.marks)

    @classmethod
    def display_college(cls):
        print("College:" , cls.college)

    @staticmethod
    def chk_marks(marks):

        if marks >= 40:
            print("Pass")

        else:
            print("Fail")

s1 = Student("Prachi" , 60)

s1.display()
Student.display_college()
Student.chk_marks(60) 