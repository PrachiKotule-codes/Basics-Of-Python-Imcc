# Container Class & Composition & delegation

class Address:
    def __init__(self , city , state):
        self.city = city
        self.state = state

    def display_Address(self):
        print("City:" , self.city)
        print("State:" , self.state)


class Student:
    def __init__(self , name , address):
        self.name = name
        self.address = address

    def display_Student(self):
        print("Name:" ,self.name)
        self.address.display_Address()

a1 = Address("Rahul" , "Maharashtra")

s1 = Student("Rahul" , a1)

s1.display_Student()    

