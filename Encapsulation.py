# first Encapsulation program
# Suppose we want to create a student class.

# Our requirements:
# 1. Create a class called Student.
# 2. Create a private variable __name.
# 3. Create a getter method get_name().
# 4. Create a setter method set_name().
# 5. Create an object and access/update its name.
 
# class Student:
#      def __init__(self , name):
#           self.__name = name

# #  Getter Method
#      def get_name(self):
#           return self.__name

# #  setter Method
#      def set_name(self):
#           return self.__name
     
# s1 = Student("Prachi")

# print("Student Name:" , s1.get_name())

# s1.set_name = ("Rohan")

# print("Updated name:" , s1.get_name())

# Imagine a bank account.
# You have ₹50,000.
# You don't want anybody to set your balance to a negative amount.
# So, we can add a condition inside our setter.

# class BankAccount:
#      def __init__(self , balance):
#           self.__balance = balance

#      def get_balance(self):
#           return self.__balance

#      def set_balance(self , balance):

#           if balance >= 0:
#                self.__balance = balance
#                print("Balance Updated Successfully !")
#           else:
#                print("Invalid Balance !")

# b1 = BankAccount(50000)

# print("Current amount: " ,b1.get_balance())

# b1.set_balance(60000)

# print("New balance", b1.get_balance())

# b1.set_balance(-10000)

# Create a class called Employee with a private attribute salary. Implement getter and setter methods to access and update the salary. Create an object and demonstrate both methods.
# class Employee:
#     def __init__(self , salary):
#         self.__salary = salary

#     def get_salary(self):
#         return self.__salary

#     def set_salary(self , salary):
        

#         if salary >= 0 :
#                self.__salary = salary
#         else: 
#             print("Invalid salary!")
     
# e1 = Employee(25000)

# print("Salary:" , e1.get_salary())

# e1.set_salary(30000)

# print("updated salary:" , e1.get_salary())
        
# Create a class called BankAccount.
# Requirements:
# 1. Create a private attribute __balance.
# 2. Initialize it using a constructor.
# 3. Create a getter method called get_balance().
# 4. Create a setter method called set_balance().
# 5. Do not allow a negative balance.
# 6. Create one object with an initial balance of ₹10,000.
# 7. Update the balance to ₹15,000 and display it.

class Bankaccount:
    def __init__(self , balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def set_balance(self , balance):
        if balance >= 10000:
            self.balance = balance
        else:
            print("Invalid Balance!")

b1 = Bankaccount(25000)

print("Current Balance:", b1.get_balance())

b1.set_balance(25000)
print("Upadted Balance:" , b1.get_balance())


        
     



     