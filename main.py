class Student:
    def __init__(self, rollno , name, marks):
        self.name = name
        self.rollno = rollno
        self.__marks = marks

    def calculate_grade(self):
         marks = self.get_marks()

         if marks >= 90:
              return "A+"

         elif marks >= 80:
              return "A+"

         elif marks >= 70:
              return "A"
         
         elif marks >= 60:
              return "B"

         elif marks >= 50:
              return "C"

         elif marks >= 40:

              return "D"

         else:
              return "Fail!"

                      

    def display(self):
            print("Roll NO:" , self.rollno )
            print("Name:" , self.name)
            print("Marks:" , self.get_marks())
            print("Grades:" , self.calculate_grade())

    def get_marks(self):
         return self.__marks

    def set_marks(self , marks):
         self.__marks = marks
        


s1 = Student(101, "Aditi", 85)
# print("Original Marks:" , s1.get_marks())

# s1.set_marks(90)
# print("Updated Marks:", s1.get_marks())

# s2 = Student(102, "Rohan", 80)

s1.display()
# print()
# s2.display()

