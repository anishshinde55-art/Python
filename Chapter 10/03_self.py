class Employee :  # class employee hai
    language="Python"  # langauge and salary are class attributes
    salary=1200000

    def getInfo(self):
        print(f"The Language is {self.language}.The salary is {self.salary}")
    @staticmethod
    def greet():
        print("Good Morning")

Anish =Employee()     #Anish is object
Anish.language="Java Script" # This is an object (instance) attribute
print(Anish.language,Anish.salary)
Anish.getInfo()
Anish.greet()
#Employee.getInfo(Anish)
#Agar self nahi diya toh employee.greet() takes 0 positional
#arguments but 1 was given wala error ayega isliye function mein self de 