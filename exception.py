# Exception Handling

class Student:
    def __init__(self , name , marks):
        self.name = name 
        self.marks = marks

    def diplay(self):
        print("Name:" , self.name)
        print("Marks:", self.marks)

    def get_marks(self):
        return self.marks

    def set_marks(self , marks):

        if marks > 0 or marks < 100:
            raise ValueError("Marks must be between 0 and 100")


        self.marks = marks

try:            

    s1 = Student("Prachi", 80)

    s1.set_marks(150)
    print("Name:" , s1.name)
    print("Marks:" , s1.marks)

except ValueError as e:
    print("Error: ", e)

