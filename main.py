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
