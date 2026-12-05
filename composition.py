# Container Class & Composition & delegation

class Address:
    def __init__(self , city , state):
        self.city = city
        self.state = state

    def display_Address(self):
        print("City:" , self.city)
