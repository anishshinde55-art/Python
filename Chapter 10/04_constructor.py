class Employee :  # class employee hai
    language="Python"  # langauge and salary are class attributes
    salary=1200000

    def __init__(self,name,salary,language): #dunder method (double underscore se start hota hai) which is automatically called
            self.name=name
            self.salary=salary
            self.language=language
    
    print("I am creating a object")


    def getInfo(self):
        print(f"The Language is {self.language}.The salary is {self.salary}")
    @staticmethod
    def greet():
        print("Good Morning")

Anish =Employee("Anish",1300000,"JavaScript")     #Anish is object
#Anish.name="Anish" # This is an object (instance) attribute
print(Anish.name,Anish.salary,Anish.language)
Anish.getInfo()
Anish.greet()
#Employee.getInfo(Anish)
#om=Employee()   #init dunder method call hota hai jab aap object  banate ho